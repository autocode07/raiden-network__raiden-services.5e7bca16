from typing import Any

import marshmallow
from eth_utils import decode_hex, encode_hex, is_checksum_address, to_checksum_address


class HexedBytes(marshmallow.fields.Field):
    """ Use `bytes` in the dataclass, serialize to hex encoding"""

    def _serialize(self, value: bytes, attr: Any, obj: Any, **kwargs: Any) -> str:
        return encode_hex(value)

    def _deserialize(self, value: str, attr: Any, data: Any, **kwargs: Any) -> bytes:
        return decode_hex(value)


class ChecksumAddress(marshmallow.fields.Field):
    """ Use `bytes` in the dataclass, serialize to checksum address"""

    def _serialize(self, value: bytes, attr: Any, obj: Any, **kwargs: Any
        ) ->str:
        """TODO: Implement this function"""
        pass

    def _deserialize(self, value: str, attr: Any, data: Any, **kwargs: Any
        ) ->bytes:
        """TODO: Implement this function"""
        pass
