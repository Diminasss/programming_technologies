# 11
import json
from typing import Type


class Thing:
    def __init__(self, name: str, cost: int) -> None:
        self.name: str = name
        self.cost: int = cost

    def __str__(self) -> str:
        return f"{self.name}: {self.cost}"


class Gun(Thing):
    def boom(self) -> None:
        print(f"{self.name}: Рататататататата")


class TableIsCrowdedException(Exception):
    pass


class GroundZeroZ(Exception):
    pass


class Table:
    def __init__(self, max_quantity: int) -> None:
        self.things = []
        self.max_quantity = max_quantity

    def __str__(self) -> str:
        line = ""
        if len(self.things) > 0:
            for x in self.things:
                line += f"{x.name}: {x.cost}\n"
        return f"{len(self.things)}/{self.max_quantity}\n{line}"

    def put_on(self, thing: Thing) -> None:
        if len(self.things) < self.max_quantity:
            self.things.append(thing)
        else:
            raise TableIsCrowdedException

    def remove_item(self, thing_name: str, cost: int) -> None:
        if len(self.things) > 0:
            for x in range(0, len(self.things)):
                if self.things[x].name == thing_name and self.things[x].cost == cost:
                    self.things.pop(x)
                    break
        else:
            raise GroundZeroZ

    def find_cost(self, cost: int) -> list[Thing]:
        result = []
        for x in self.things:
            if x.cost == cost:
                result.append(x)
        return result

    def find_name(self, name: str) -> list[Thing]:
        result = []
        for x in self.things:
            if x.name == name:
                result.append(x)
        return result

    def get_all_price(self) -> int:
        if len(self.things) > 0:
            price = 0
            for x in self.things:
                price += x.cost
            return price
        else:
            return 0

    def to_json(self):
        with open("table.json", "w", encoding="utf-8") as f:
            dump = json.dumps(self, default=lambda o: o.__dict__, sort_keys=True, indent=4)
            f.write(dump)

    def from_json(self, class_prototype: Type[Thing]) -> None:
        with open("table.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            self.things = [class_prototype(str(x["name"]), int(x["cost"])) for x in data["things"]]
            self.max_quantity = int(data["max_quantity"])

    def to_txt(self):
        with open("table.txt", "w", encoding="utf-8") as f:
            dump = json.dumps(self, default=lambda o: o.__dict__, sort_keys=True, indent=4)
            f.write(dump)

    def from_txt(self, class_prototype: Type[Thing]) -> None:
        with open("table.txt", "r", encoding="utf-8") as f:
            data = json.load(f)
            self.things = [class_prototype(str(x["name"]), int(x["cost"])) for x in data["things"]]
            self.max_quantity = int(data["max_quantity"])
