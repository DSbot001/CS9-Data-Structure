import pytest
from Tea import Tea
from CustomTea import CustomTea
from SpecialtyTea import SpecialtyTea
from TeaOrder import TeaOrder
from OrderQueue import OrderQueue, QueueEmptyException


# ---------- Tea ----------

def test_tea_setters():
    t = Tea("S")
    t.setPrice(4.5)
    t.setSize("L")
    assert t.getPrice() == 4.5
    assert t.getSize() == "L"


# ---------- CustomTea ----------
def test_custom_base_prices():
    assert CustomTea("S", "green").getPrice() == 10.00
    assert CustomTea("M", "green").getPrice() == 15.00
    assert CustomTea("L", "green").getPrice() == 20.00




def test_custom_base_get_set():
    c = CustomTea("S", "green")
    assert c.getBase() == "green"
    c.setBase("oolong")
    assert c.getBase() == "oolong"


def test_custom_flavor_prices():
    s = CustomTea("S", "green")
    s.addFlavor("honey")
    assert s.getPrice() == pytest.approx(10.25)
    m = CustomTea("M", "green")
    m.addFlavor("honey")
    m.addFlavor("mint")
    assert m.getPrice() == pytest.approx(16.00)
    l = CustomTea("L", "green")
    for f in ["a", "b", "c"]:
        l.addFlavor(f)
    assert l.getPrice() == pytest.approx(22.25)
    assert l.flavors == ["a", "b", "c"]


def test_custom_details_no_flavors():
    c = CustomTea("M", "black")
    assert c.getTeaDetails() == \
        "CUSTOM TEA\nSize: M\nBase: black\nFlavors:\nPrice: $15.00\n"


def test_custom_details_with_flavors():
    c = CustomTea("S", "green")
    c.addFlavor("honey")
    c.addFlavor("lemon")
    assert c.getTeaDetails() == (
        "CUSTOM TEA\nSize: S\nBase: green\nFlavors:\n"
        "\t+ honey\n\t+ lemon\nPrice: $10.50\n"
    )


# ---------- SpecialtyTea ----------
def test_specialty_prices():
    assert SpecialtyTea("S", "Matcha").getPrice() == 12.00
    assert SpecialtyTea("M", "Matcha").getPrice() == 16.00
    assert SpecialtyTea("L", "Matcha").getPrice() == 20.00


def test_specialty_details():
    s = SpecialtyTea("L", "Earl Grey")
    assert s.name == "Earl Grey"
    assert s.getPrice() == 20.00
    assert s.getTeaDetails() == (
        "SPECIALTY TEA\n"
        "Size: L\n"
        "Name: Earl Grey\n"
        "Price: $20.00\n"
    )


# ---------- TeaOrder ----------


def test_order_description():
    o = TeaOrder(120)
    c = CustomTea("S", "green")
    c.addFlavor("honey")
    o.addTea(c)
    o.addTea(SpecialtyTea("M", "Matcha"))
    assert o.getOrderDescription() == (
        "******\n"
        "Shipping Distance: 120 miles\n"
        "CUSTOM TEA\nSize: S\nBase: green\nFlavors:\n\t+ honey\nPrice: $10.25\n"
        "\n----\n"
        "SPECIALTY TEA\nSize: M\nName: Matcha\nPrice: $16.00\n"
        "\n----\n"
        "TOTAL ORDER PRICE: $26.25\n"
        "******\n"
    )


def test_queue_interleaved():
    q = OrderQueue()
    q.addOrder(TeaOrder(10))
    q.addOrder(TeaOrder(30))
    assert "30 miles" in q.processNextOrder()
    q.addOrder(TeaOrder(20))
    q.addOrder(TeaOrder(5))
    assert "20 miles" in q.processNextOrder()
    assert "10 miles" in q.processNextOrder()
    assert "5 miles" in q.processNextOrder()
    with pytest.raises(QueueEmptyException):
        q.processNextOrder()
