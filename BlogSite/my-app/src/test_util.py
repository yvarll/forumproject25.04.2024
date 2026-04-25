import unittest
from unittest.mock import MagicMock
from app.main import utils

class UtilsTestCase(unittest.TestCase):

    def test_dms_to_dd_north_east(self):
        result = utils.dms_to_dd(41, 0, 0, 'N', 29, 0, 0, 'E')
        self.assertAlmostEqual(result[0], 41.0)
        self.assertAlmostEqual(result[1], 29.0)

    def test_dms_to_dd_south_west(self):
        result = utils.dms_to_dd(41, 0, 0, 'S', 29, 0, 0, 'W')
        self.assertAlmostEqual(result[0], -41.0)
        self.assertAlmostEqual(result[1], -29.0)

    def test_parse_response_200(self):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "date": "2023-06-01", "id": "some-id", "url": "http://nasa.gov/image.jpg"
        }
        result = utils.parse_response(mock_response)
        self.assertEqual(result["txt"], "2023-06-01 - some-id")
        self.assertEqual(result["url"], "http://nasa.gov/image.jpg")

    def test_parse_response_404(self):
        mock_response = MagicMock()
        mock_response.status_code = 404
        result = utils.parse_response(mock_response)
        self.assertIn("Couldn't find", result["txt"])

    def test_parse_response_other(self):
        mock_response = MagicMock()
        mock_response.status_code = 500
        result = utils.parse_response(mock_response)
        self.assertIn("Something went wrong", result["txt"])
