# -*- coding: UTF-8 -*-
import os
import unittest

from vgmdb.parsers import org

base = os.path.dirname(__file__)


class TestOrgs(unittest.TestCase):
    def setUp(self):
        pass

    def test_dogear_old(self):
        dogear_code = file(os.path.join(base, "org_dogear.html"), "r").read()
        dogear = org.parse_page(dogear_code)
        self.assertEqual("Dog Ear Records Co., Ltd.", dogear["name"])
        self.assertEqual("Media / Entertainment Company", dogear["type"])
        self.assertEqual("Japan", dogear["region"])
        self.assertEqual("Nobuo Uematsu", dogear["staff"][1]["names"]["en"])
        self.assertEqual("Hiroki Ogawa", dogear["staff"][0]["names"]["en"])
        self.assertEqual(True, dogear["staff"][0]["owner"])
        self.assertEqual(7, len(dogear["staff"]))
        self.assertEqual("", dogear["description"])
        self.assertEqual(30, len(dogear["releases"]))
        self.assertEqual("DERP-10012~4", dogear["releases"][0]["catalog"])
        self.assertEqual("album/22773", dogear["releases"][0]["link"])
        self.assertEqual(
            "THE LAST STORY Original Soundtrack", dogear["releases"][0]["titles"]["en"]
        )
        self.assertEqual("2011-02-23", dogear["releases"][0]["date"])
        self.assertEqual("Publisher", dogear["releases"][0]["role"])
        self.assertEqual(
            "https://thumb-media.vgm.io/orgs/53/135/135-1246205463.gif",
            dogear["picture_small"],
        )
        self.assertEqual(
            "https://media.vgm.io/orgs/53/135/135-1246205463.gif",
            dogear["picture_full"],
        )

    def test_vagrancy_old(self):
        vagrancy_code = file(os.path.join(base, "org_vagrancy.html"), "r").read()
        vagrancy = org.parse_page(vagrancy_code)
        self.assertEqual("VAGRANCY", vagrancy["name"])
        self.assertEqual("Akiko Shikata", vagrancy["staff"][0]["names"]["en"])
        self.assertEqual("志方あきこ", vagrancy["staff"][0]["names"]["ja"])
        self.assertEqual("2012-11", vagrancy["releases"][8]["date"])
        self.assertEqual("Comic Market 74", vagrancy["releases"][0]["event"]["name"])
        self.assertEqual("C74", vagrancy["releases"][0]["event"]["shortname"])
        self.assertEqual("event/29", vagrancy["releases"][0]["event"]["link"])

    def test_dogear(self):
        dogear_code = open(os.path.join(base, "org_dogear.html"), "r").read()
        dogear = org.parse_page(dogear_code)
        self.assertEqual("Dog Ear Records Co., Ltd.", dogear["name"])
        self.assertEqual("Media / Entertainment Company", dogear["type"])
        self.assertEqual("Japan", dogear["region"])
        self.assertEqual("Hiroki Ogawa", dogear["staff"][0]["names"]["en"])
        self.assertEqual("Nobuo Uematsu", dogear["staff"][1]["names"]["en"])
        self.assertEqual(True, dogear["staff"][0]["owner"])
        self.assertEqual(7, len(dogear["staff"]))
        self.assertEqual("", dogear["description"])
        self.assertEqual(30, len(dogear["releases"]))
        self.assertEqual("DERP-10012~4", dogear["releases"][0]["catalog"])
        self.assertEqual("album/22773", dogear["releases"][0]["link"])
        self.assertEqual(
            "UnchainBlades ReXX Original Soundtrack",
            dogear["releases"][2]["titles"]["en"],
        )
        self.assertEqual("2011-03-16", dogear["releases"][1]["date"])
        self.assertEqual("Publisher, Copyright", dogear["releases"][1]["role"])
        self.assertEqual(
            "https://thumb-media.vgm.io/orgs/53/135/135-1246205463.gif",
            dogear["picture_small"],
        )
        self.assertEqual(
            "https://media.vgm.io/orgs/53/135/135-1246205463.gif",
            dogear["picture_full"],
        )

    def test_vagrancy(self):
        vagrancy_code = open(os.path.join(base, "org_vagrancy.html"), "r").read()
        vagrancy = org.parse_page(vagrancy_code)
        self.assertEqual("VAGRANCY", vagrancy["name"])
        self.assertEqual("Akiko Shikata", vagrancy["staff"][0]["names"]["en"])
        self.assertEqual("志方あきこ", vagrancy["staff"][0]["names"]["ja"])
        self.assertEqual("2012-11", vagrancy["releases"][-2]["date"])
        self.assertEqual("Comic Market 67", vagrancy["releases"][4]["event"]["name"])
        self.assertEqual("event/15", vagrancy["releases"][4]["event"]["link"])

    def test_vagrancy_logged_in(self):
        vagrancy_code = file(
            os.path.join(base, "org_vagrancy_logged_in.html"), "r"
        ).read()
        vagrancy = org.parse_page(vagrancy_code)
        self.assertEqual("Doujin Group / Independent", vagrancy["type"])
        self.assertEqual(30, len(vagrancy["releases"]))


if __name__ == "__main__":
    unittest.main()
