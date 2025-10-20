from django.core.exceptions import ValidationError
import os


ALLOWED_IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png']
ALLOWED_AUDIO_EXTENSIONS = ['.mp3', '.m4a', '.wav']
ALLOWED_DOC_EXTENSIONS = ['.pdf']
MAX_FILE_SIZE = 10 * 1024 * 1024 # 10 MB


def validate_file_extension_and_size(file):
    name = file.name.lower()
    ext = os.path.splitext(name)[1]
    allowed_exts = ALLOWED_IMAGE_EXTENSIONS + ALLOWED_AUDIO_EXTENSIONS + ALLOWED_DOC_EXTENSIONS
    if ext not in allowed_exts:
        raise ValidationError(f"File type not supported: {ext}")
    if file.size > MAX_FILE_SIZE:
        raise ValidationError(f"File too large. Max size is {MAX_FILE_SIZE} bytes")