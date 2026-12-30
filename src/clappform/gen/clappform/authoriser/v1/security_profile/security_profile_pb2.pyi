from clappform.gen.google.api import annotations_pb2 as _annotations_pb2
from clappform.gen.grpc.gateway.protoc_gen_openapiv2.options import annotations_pb2 as _annotations_pb2_1
from clappform.gen.clappform.v1.commons import commons_pb2 as _commons_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Authorities(_message.Message):
    __slots__ = ("authorities", "pagination")
    AUTHORITIES_FIELD_NUMBER: _ClassVar[int]
    PAGINATION_FIELD_NUMBER: _ClassVar[int]
    authorities: _containers.RepeatedCompositeFieldContainer[Authority]
    pagination: _commons_pb2.Pagination
    def __init__(self, authorities: _Optional[_Iterable[_Union[Authority, _Mapping]]] = ..., pagination: _Optional[_Union[_commons_pb2.Pagination, _Mapping]] = ...) -> None: ...

class ReadOneRequest(_message.Message):
    __slots__ = ("authority",)
    AUTHORITY_FIELD_NUMBER: _ClassVar[int]
    authority: str
    def __init__(self, authority: _Optional[str] = ...) -> None: ...

class RoleMapping(_message.Message):
    __slots__ = ("claim_value", "role_ids")
    CLAIM_VALUE_FIELD_NUMBER: _ClassVar[int]
    ROLE_IDS_FIELD_NUMBER: _ClassVar[int]
    claim_value: str
    role_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, claim_value: _Optional[str] = ..., role_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class CreateProfile(_message.Message):
    __slots__ = ("authority", "client_id", "app_id", "type", "certificate", "private_key", "webhook_secret", "default_roles", "auto_initiate", "default_user_info", "issuer_url", "role_claim", "scopes", "role_mappings", "scim_token", "auth_method")
    AUTHORITY_FIELD_NUMBER: _ClassVar[int]
    CLIENT_ID_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CERTIFICATE_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_KEY_FIELD_NUMBER: _ClassVar[int]
    WEBHOOK_SECRET_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_ROLES_FIELD_NUMBER: _ClassVar[int]
    AUTO_INITIATE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_USER_INFO_FIELD_NUMBER: _ClassVar[int]
    ISSUER_URL_FIELD_NUMBER: _ClassVar[int]
    ROLE_CLAIM_FIELD_NUMBER: _ClassVar[int]
    SCOPES_FIELD_NUMBER: _ClassVar[int]
    ROLE_MAPPINGS_FIELD_NUMBER: _ClassVar[int]
    SCIM_TOKEN_FIELD_NUMBER: _ClassVar[int]
    AUTH_METHOD_FIELD_NUMBER: _ClassVar[int]
    authority: str
    client_id: str
    app_id: str
    type: str
    certificate: bytes
    private_key: bytes
    webhook_secret: bytes
    default_roles: _containers.RepeatedScalarFieldContainer[str]
    auto_initiate: bool
    default_user_info: bytes
    issuer_url: str
    role_claim: str
    scopes: str
    role_mappings: _containers.RepeatedCompositeFieldContainer[RoleMapping]
    scim_token: bytes
    auth_method: str
    def __init__(self, authority: _Optional[str] = ..., client_id: _Optional[str] = ..., app_id: _Optional[str] = ..., type: _Optional[str] = ..., certificate: _Optional[bytes] = ..., private_key: _Optional[bytes] = ..., webhook_secret: _Optional[bytes] = ..., default_roles: _Optional[_Iterable[str]] = ..., auto_initiate: bool = ..., default_user_info: _Optional[bytes] = ..., issuer_url: _Optional[str] = ..., role_claim: _Optional[str] = ..., scopes: _Optional[str] = ..., role_mappings: _Optional[_Iterable[_Union[RoleMapping, _Mapping]]] = ..., scim_token: _Optional[bytes] = ..., auth_method: _Optional[str] = ...) -> None: ...

class UpdateProfile(_message.Message):
    __slots__ = ("authority", "app_id", "certificate", "private_key", "webhook_secret", "default_roles", "auto_initiate", "default_user_info", "issuer_url", "role_claim", "scopes", "role_mappings", "scim_token", "auth_method")
    AUTHORITY_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    CERTIFICATE_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_KEY_FIELD_NUMBER: _ClassVar[int]
    WEBHOOK_SECRET_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_ROLES_FIELD_NUMBER: _ClassVar[int]
    AUTO_INITIATE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_USER_INFO_FIELD_NUMBER: _ClassVar[int]
    ISSUER_URL_FIELD_NUMBER: _ClassVar[int]
    ROLE_CLAIM_FIELD_NUMBER: _ClassVar[int]
    SCOPES_FIELD_NUMBER: _ClassVar[int]
    ROLE_MAPPINGS_FIELD_NUMBER: _ClassVar[int]
    SCIM_TOKEN_FIELD_NUMBER: _ClassVar[int]
    AUTH_METHOD_FIELD_NUMBER: _ClassVar[int]
    authority: str
    app_id: str
    certificate: bytes
    private_key: bytes
    webhook_secret: bytes
    default_roles: _containers.RepeatedScalarFieldContainer[str]
    auto_initiate: bool
    default_user_info: bytes
    issuer_url: str
    role_claim: str
    scopes: str
    role_mappings: _containers.RepeatedCompositeFieldContainer[RoleMapping]
    scim_token: bytes
    auth_method: str
    def __init__(self, authority: _Optional[str] = ..., app_id: _Optional[str] = ..., certificate: _Optional[bytes] = ..., private_key: _Optional[bytes] = ..., webhook_secret: _Optional[bytes] = ..., default_roles: _Optional[_Iterable[str]] = ..., auto_initiate: bool = ..., default_user_info: _Optional[bytes] = ..., issuer_url: _Optional[str] = ..., role_claim: _Optional[str] = ..., scopes: _Optional[str] = ..., role_mappings: _Optional[_Iterable[_Union[RoleMapping, _Mapping]]] = ..., scim_token: _Optional[bytes] = ..., auth_method: _Optional[str] = ...) -> None: ...

class Authority(_message.Message):
    __slots__ = ("id", "authority", "type", "auto_initiate", "issuer_url", "role_claim", "scopes", "role_mappings", "default_roles", "auth_method", "public_key_pem", "public_key_jwk", "key_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    AUTHORITY_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    AUTO_INITIATE_FIELD_NUMBER: _ClassVar[int]
    ISSUER_URL_FIELD_NUMBER: _ClassVar[int]
    ROLE_CLAIM_FIELD_NUMBER: _ClassVar[int]
    SCOPES_FIELD_NUMBER: _ClassVar[int]
    ROLE_MAPPINGS_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_ROLES_FIELD_NUMBER: _ClassVar[int]
    AUTH_METHOD_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_KEY_PEM_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_KEY_JWK_FIELD_NUMBER: _ClassVar[int]
    KEY_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    authority: str
    type: str
    auto_initiate: bool
    issuer_url: str
    role_claim: str
    scopes: str
    role_mappings: _containers.RepeatedCompositeFieldContainer[RoleMapping]
    default_roles: _containers.RepeatedScalarFieldContainer[str]
    auth_method: str
    public_key_pem: str
    public_key_jwk: str
    key_id: str
    def __init__(self, id: _Optional[str] = ..., authority: _Optional[str] = ..., type: _Optional[str] = ..., auto_initiate: bool = ..., issuer_url: _Optional[str] = ..., role_claim: _Optional[str] = ..., scopes: _Optional[str] = ..., role_mappings: _Optional[_Iterable[_Union[RoleMapping, _Mapping]]] = ..., default_roles: _Optional[_Iterable[str]] = ..., auth_method: _Optional[str] = ..., public_key_pem: _Optional[str] = ..., public_key_jwk: _Optional[str] = ..., key_id: _Optional[str] = ...) -> None: ...

class KeypairRequest(_message.Message):
    __slots__ = ("authority",)
    AUTHORITY_FIELD_NUMBER: _ClassVar[int]
    authority: str
    def __init__(self, authority: _Optional[str] = ...) -> None: ...

class Keypair(_message.Message):
    __slots__ = ("public_key_pem", "public_key_jwk", "key_id")
    PUBLIC_KEY_PEM_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_KEY_JWK_FIELD_NUMBER: _ClassVar[int]
    KEY_ID_FIELD_NUMBER: _ClassVar[int]
    public_key_pem: str
    public_key_jwk: str
    key_id: str
    def __init__(self, public_key_pem: _Optional[str] = ..., public_key_jwk: _Optional[str] = ..., key_id: _Optional[str] = ...) -> None: ...
