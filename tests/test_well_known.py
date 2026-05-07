import uuid

from auld.magic import MAGIC_NUMBER, MAGIC_STRING, MAGIC_UUID


def test_magic_string_is_str():
    assert isinstance(MAGIC_STRING, str)


def test_magic_string_starts_with_x():
    assert MAGIC_STRING.startswith("X-")


def test_magic_number_is_int():
    assert isinstance(MAGIC_NUMBER, int)


def test_magic_uuid_is_uuid():
    assert isinstance(MAGIC_UUID, uuid.UUID)


def test_string_converts_to_uuid():
    magic_uuid_string = MAGIC_STRING.removeprefix("X-")
    assert uuid.UUID(magic_uuid_string) == MAGIC_UUID


def test_string_converts_to_number():
    magic_uuid_string = MAGIC_STRING.removeprefix("X-")
    assert int(uuid.UUID(magic_uuid_string)) == MAGIC_NUMBER


def test_uuid_converts_to_string():
    magic_uuid_string = MAGIC_STRING.removeprefix("X-")
    assert str(MAGIC_UUID) == magic_uuid_string


def test_uuid_converts_to_number():
    assert int(MAGIC_UUID) == MAGIC_NUMBER


def test_number_converts_to_string():
    magic_uuid_string = MAGIC_STRING.removeprefix("X-")
    assert str(uuid.UUID(int=MAGIC_NUMBER)) == magic_uuid_string


def test_number_converts_to_uuid():
    assert uuid.UUID(int=MAGIC_NUMBER) == MAGIC_UUID
