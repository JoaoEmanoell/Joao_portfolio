from pathlib import Path

from cloudinary_storage.storage import (
    MediaCloudinaryStorage,
    RawMediaCloudinaryStorage,
)


class PortfolioMediaStorage(MediaCloudinaryStorage):

    def _get_storage(self, name):
        if Path(name).suffix.lower() == '.pdf':
            return RawMediaCloudinaryStorage()

        return MediaCloudinaryStorage()

    def _save(self, name, content):
        return self._get_storage(name)._save(name, content)

    def url(self, name):
        return self._get_storage(name).url(name)

    def exists(self, name):
        return self._get_storage(name).exists(name)

    def delete(self, name):
        return self._get_storage(name).delete(name)

    def _open(self, name, mode='rb'):
        return self._get_storage(name)._open(name, mode)
