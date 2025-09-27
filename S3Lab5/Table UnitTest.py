import unittest
from typing import List

import json
from Table import Table, Thing, Gun, TableIsCrowdedException, GroundZeroZ


class TestTable(unittest.TestCase):
    def setUp(self):
        self.table = Table(3)

    def test_put_on(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        self.assertEqual(len(self.table.things), 3)
        self.assertEqual(self.table.things[0].name, "thing1")
        self.assertEqual(self.table.things[1].name, "thing2")
        self.assertEqual(self.table.things[2].name, "thing3")

    def test_put_on_exception(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)
        thing4 = Thing("thing4", 400)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        with self.assertRaises(TableIsCrowdedException):
            self.table.put_on(thing4)

    def test_remove_item(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        self.table.remove_item("thing2", 200)

        self.assertEqual(len(self.table.things), 2)
        self.assertEqual(self.table.things[0].name, "thing1")
        self.assertEqual(self.table.things[1].name, "thing3")

    def test_find_cost(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        result = self.table.find_cost(200)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].name, "thing2")

    def test_find_name(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        result = self.table.find_name("thing2")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].name, "thing2")

    def test_get_all_price(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        result = self.table.get_all_price()

        self.assertEqual(result, 600)

    def test_to_json(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        self.table.to_json()

        with open("table.json", "r", encoding="utf-8") as f:
            data = json.load(f)


        self.assertEqual(len(data["things"]), 3)
        self.assertEqual(data["things"][0]["name"], "thing1")
        self.assertEqual(data["things"][1]["name"], "thing2")
        self.assertEqual(data["things"][2]["name"], "thing3")
        self.assertEqual(data["max_quantity"], 3)

    def test_from_json(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        self.table.to_json()

        new_table = Table(3)
        new_table.from_json(Thing)

        self.assertEqual(len(new_table.things), 3)
        self.assertEqual(new_table.things[0].name, "thing1")
        self.assertEqual(new_table.things[1].name, "thing2")
        self.assertEqual(new_table.things[2].name, "thing3")
        self.assertEqual(new_table.max_quantity, 3)

    def test_to_txt(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        self.table.to_txt()

        with open("table.txt", "r", encoding="utf-8") as f:
            data = json.load(f)

        self.assertEqual(len(data["things"]), 3)
        self.assertEqual(data["things"][0]["name"], "thing1")
        self.assertEqual(data["things"][1]["name"], "thing2")
        self.assertEqual(data["things"][2]["name"], "thing3")
        self.assertEqual(data["max_quantity"], 3)

    def test_from_txt(self):
        thing1 = Thing("thing1", 100)
        thing2 = Thing("thing2", 200)
        thing3 = Thing("thing3", 300)

        self.table.put_on(thing1)
        self.table.put_on(thing2)
        self.table.put_on(thing3)

        self.table.to_txt()

        new_table = Table(3)
        new_table.from_txt(Thing)

        self.assertEqual(len(new_table.things), 3)
        self.assertEqual(new_table.things[0].name, "thing1")
        self.assertEqual(new_table.things[1].name, "thing2")
        self.assertEqual(new_table.things[2].name, "thing3")
        self.assertEqual(new_table.max_quantity, 3)


if __name__ == '__main__':
    unittest.main()