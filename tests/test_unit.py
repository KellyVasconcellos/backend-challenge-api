import pytest

from src.schemas.password_schema import PasswordSchema


def test_accepts_valid_password():
    data = {
        "password" : "AbTp9fok@"
    }

    instance = PasswordSchema(**data)

    assert instance.password == "AbTp9fok@"


def test_rejects_empty_password():
    data = {
        "password" : ""
    }

    with pytest.raises(ValueError) as excinfo:
        PasswordSchema(**data)

    assert "Senha deve ter 9 ou mais caracteres" in str(excinfo.value)


def test_fails_with_short_password():
    data = {
        "password" : "AbTp9!"
    }

    with pytest.raises(ValueError) as excinfo:
        PasswordSchema(**data)

    assert "Senha deve ter 9 ou mais caracteres" in str(excinfo.value)


def test_fails_password_with_space():
    data = {
        "password" : "AbTp9 fok"
    }

    with pytest.raises(ValueError) as excinfo:
        PasswordSchema(**data)

    assert "não conter espaços" in str(excinfo.value)


def test_rejects_missing_uppercase():
    data = {
        "password" : "abtp9!fok"
    }

    with pytest.raises(ValueError) as excinfo:
        PasswordSchema(**data)

    assert ("A senha deve conter ao menos um dígito, uma letra minúscula, uma letra maiúscula e um caractere "
            "especial: !@#$%^&*()-+") in str(excinfo.value)


def test_rejects_missing_lowercase():
    data = {
        "password" : "ABTP9!FOK"
    }

    with pytest.raises(ValueError) as excinfo:
        PasswordSchema(**data)

    assert ("A senha deve conter ao menos um dígito, uma letra minúscula, uma letra maiúscula e um caractere "
            "especial: !@#$%^&*()-+") in str(excinfo.value)


def test_rejects_missing_number():
    data = {
        "password" : "AbTp!fok@"
    }

    with pytest.raises(ValueError) as excinfo:
        PasswordSchema(**data)

    assert ("A senha deve conter ao menos um dígito, uma letra minúscula, uma letra maiúscula e um caractere "
            "especial: !@#$%^&*()-+") in str(excinfo.value)


def test_rejects_missing_special_character():
    data = {
        "password" : "AbTp9fok1"
    }

    with pytest.raises(ValueError) as excinfo:
        PasswordSchema(**data)

    assert ("A senha deve conter ao menos um dígito, uma letra minúscula, uma letra maiúscula e um caractere "
            "especial: !@#$%^&*()-+") in str(excinfo.value)


def test_rejects_invalid_special_character():
    data = {
        "password" : "AbTp9fok="
    }

    with pytest.raises(ValueError) as excinfo:
        PasswordSchema(**data)

    assert ("A senha deve conter ao menos um dígito, uma letra minúscula, uma letra maiúscula e um caractere "
            "especial: !@#$%^&*()-+") in str(excinfo.value)


def test_fails_password_with_repeated_items():
    data = {
        "password" : "AbTp9!foA"
    }

    with pytest.raises(ValueError) as excinfo:
        PasswordSchema(**data)

    assert "Não deve possuir caracteres repetidos" in str(excinfo.value)
