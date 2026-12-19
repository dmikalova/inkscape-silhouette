import unittest

from silhouette.Graphtec import (
    PRODUCT_ID_SILHOUETTE_CAMEO5ALPHA,
    PRODUCT_ID_SILHOUETTE_CAMEO5ALPHA_PLUS,
    SilhouetteCameo,
    _hardware_by_product_id,
)


class RegistrationMarkSettingsTest(unittest.TestCase):
    def test_cameo5_alpha_profiles_have_no_horizontal_margin(self):
        for product_id in (
            PRODUCT_ID_SILHOUETTE_CAMEO5ALPHA,
            PRODUCT_ID_SILHOUETTE_CAMEO5ALPHA_PLUS,
        ):
            self.assertEqual(
                _hardware_by_product_id(product_id)["margin_left_mm"], 0.0
            )

    def test_regmark_size_commands(self):
        # The helpers do not use the device, so skip the USB probe.
        dev = SilhouetteCameo.__new__(SilhouetteCameo)
        # __del__ closes the command transcript, which __init__ sets.
        dev.commands = None
        # The defaults give the commands that were hardcoded before.
        self.assertEqual(dev.regmark_length_mm_cmd(20.0), "TB51,400")
        self.assertEqual(dev.regmark_thickness_mm_cmd(0.5), "TB53,10")
        # Silhouette Card Maker prints 26.84 mm long, 1 mm thick marks.
        self.assertEqual(dev.regmark_length_mm_cmd(26.84), "TB51,537")
        self.assertEqual(dev.regmark_thickness_mm_cmd(1.0), "TB53,20")


if __name__ == "__main__":
    unittest.main()
