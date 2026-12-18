"""Sanitized command-line diagnostics."""

from pydantic import ValidationError

_MAX_LINES = 7
_MAX_LINE_LENGTH = 400


def validation_diagnostic(error: ValidationError, *, limit: int | None = None) -> str:
    """Name each refused field and its rule, never the value that was supplied."""
    issues = error.errors(include_input=False, include_url=False)
    fields = "; ".join(f"{'.'.join(str(part) for part in item['loc'])}: {item['msg']}" for item in issues[:limit])
    if limit is not None and len(issues) > limit:
        fields += f"; ещё ошибок: {len(issues) - limit}"
    return f"Некорректная конфигурация: {fields}. Проверьте YAML и переменные окружения."


def command_diagnostic(error: Exception) -> str:
    """Keep the cause and final recovery instructions visible on a small terminal."""
    if isinstance(error, ValidationError):
        message = validation_diagnostic(error, limit=5)
    elif isinstance(error, OSError):
        message = f"Ошибка ввода-вывода: {type(error).__name__}: {error}"
        if isinstance(error, IsADirectoryError):
            message += "\nУкажите путь к файлу вместо каталога."
        elif isinstance(error, PermissionError):
            message += "\nПроверьте права доступа к файлу и его родительскому каталогу."
        elif isinstance(error, FileNotFoundError):
            message += "\nПроверьте путь и наличие родительского каталога."
    else:
        message = str(error) or type(error).__name__
    lines = message.splitlines()
    if len(lines) > _MAX_LINES:
        lines = [*lines[:4], f"… пропущено строк: {len(lines) - 6} …", *lines[-2:]]
    return "\n".join(line if len(line) <= _MAX_LINE_LENGTH else line[:260] + " … " + line[-137:] for line in lines)
