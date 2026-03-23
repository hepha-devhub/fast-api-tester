from __future__ import annotations

from pathlib import Path
from typing import Any, Optional, Union

import yaml


class YamlFileReader:
    """
    YAML 파일을 안전하게 읽기 위한 간단 유틸 클래스.

    - `yaml.safe_load`를 사용해서, 불필요한 객체 생성/실행을 피합니다.
    - 빈 파일이면 `default`를 반환합니다.
    """

    def __init__(self, *, encoding: str = "utf-8") -> None:
        self._encoding = encoding

    def load(self, file_path: Union[str, Path], *, default: Any = None) -> Any:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"YAML file not found: {path}")

        content = path.read_text(encoding=self._encoding)
        if content.strip() == "":
            return default

        data = yaml.safe_load(content)
        return default if data is None else data

    def load_as_dict(
        self,
        file_path: Union[str, Path],
        *,
        default: Optional[dict] = None,
    ) -> dict:
        data = self.load(file_path, default=default)
        if data is None:
            return {} if default is None else default
        if not isinstance(data, dict):
            raise TypeError("YAML root must be a mapping/dict to use load_as_dict().")
        return data

    def get_value(
        self,
        file_path: Union[str, Path],
        key_path: str,
        *,
        default: Any = None,
        raise_if_missing: bool = False,
        separator: str = ".",
    ) -> Any:
        """
        YAML에서 특정 값을 바로 꺼내는 헬퍼.

        예: key_path="server.host"  ->  data["server"]["host"]

        - 경로가 없으면 `default`를 반환합니다.
        - `raise_if_missing=True`면 KeyError를 발생시킵니다.
        """
        data = self.load(file_path, default=None)
        if data is None:
            if raise_if_missing:
                raise KeyError(f"Key path not found (empty YAML): {key_path}")
            return default

        if key_path.strip() == "":
            return data

        current: Any = data
        for key in key_path.split(separator):
            if isinstance(current, dict) and key in current:
                current = current[key]
                continue

            if raise_if_missing:
                raise KeyError(f"Key path not found: {key_path}")
            return default

        return current

