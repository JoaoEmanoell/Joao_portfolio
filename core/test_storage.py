from unittest.mock import Mock, patch

from django.core.files.base import ContentFile
from django.test import SimpleTestCase

from core.storage import PortfolioMediaStorage


class PortfolioMediaStorageTests(SimpleTestCase):

    def setUp(self):
        self.storage = PortfolioMediaStorage()

    @patch('core.storage.RawMediaCloudinaryStorage')
    def test_pdf_storage(self, mock_storage):
        result = self.storage._get_storage('certificate.pdf')
        self.assertIs(result, mock_storage.return_value)

    @patch('core.storage.RawMediaCloudinaryStorage')
    def test_uppercase_pdf_storage(self, mock_storage):
        result = self.storage._get_storage('certificate.PDF')
        self.assertIs(result, mock_storage.return_value)

    @patch('core.storage.MediaCloudinaryStorage')
    def test_image_storage(self, mock_storage):
        result = self.storage._get_storage('profile.jpeg')
        self.assertIs(result, mock_storage.return_value)

    def test_save(self):
        backend = Mock()
        content = ContentFile(b'test')
        backend._save.return_value = 'profile.jpeg'

        with patch.object(
            self.storage, '_get_storage', return_value=backend
        ):
            result = self.storage._save('profile.jpeg', content)

        backend._save.assert_called_once_with(
            'profile.jpeg', content
        )
        self.assertEqual(result, 'profile.jpeg')

    def test_url(self):
        backend = Mock()
        backend.url.return_value = 'https://example.com/file.pdf'

        with patch.object(
            self.storage, '_get_storage', return_value=backend
        ):
            result = self.storage.url('file.pdf')

        backend.url.assert_called_once_with('file.pdf')
        self.assertEqual(result, 'https://example.com/file.pdf')

    def test_exists(self):
        backend = Mock()
        backend.exists.return_value = True

        with patch.object(
            self.storage, '_get_storage', return_value=backend
        ):
            result = self.storage.exists('file.pdf')

        backend.exists.assert_called_once_with('file.pdf')
        self.assertTrue(result)

    def test_delete(self):
        backend = Mock()

        with patch.object(
            self.storage, '_get_storage', return_value=backend
        ):
            self.storage.delete('file.pdf')

        backend.delete.assert_called_once_with('file.pdf')

    def test_open(self):
        backend = Mock()
        content = ContentFile(b'test')
        backend._open.return_value = content

        with patch.object(
            self.storage, '_get_storage', return_value=backend
        ):
            result = self.storage._open('file.pdf')

        backend._open.assert_called_once_with('file.pdf', 'rb')
        self.assertIs(result, content)
