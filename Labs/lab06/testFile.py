from Apartment import Apartment
from lab06 import (
    ensureSortedAscending,
    getAffordableApartments,
    getBestApartment,
    getWorstApartment,
    mergesort,
)


def test_apartment_details():
    apartment = Apartment(1200, 200, "average")
    assert apartment.getRent() == 1200
    assert apartment.getMetersFromUCSB() == 200
    assert apartment.getCondition() == "average"
    assert apartment.getApartmentDetails() == (
        "(Apartment) Rent: $1200, Distance From UCSB: 200m, Condition: average"
    )


def test_comparisons_and_sort():
    cheapest = Apartment(900, 400, "bad")
    closest = Apartment(1000, 100, "bad")
    excellent = Apartment(1000, 200, "excellent")
    average = Apartment(1000, 200, "average")
    bad = Apartment(1000, 200, "bad")

    assert cheapest < closest < excellent < average < bad
    assert bad > average > excellent > closest > cheapest
    assert average == Apartment(1000, 200, "average")
    assert not (average == bad)

    apartments = [bad, average, excellent, cheapest, closest]
    assert not ensureSortedAscending(apartments)
    mergesort(apartments)
    assert apartments == [cheapest, closest, excellent, average, bad]
    assert ensureSortedAscending(apartments)
    assert ensureSortedAscending([])


def test_best_and_worst():
    best = Apartment(900, 400, "bad")
    worst = Apartment(1200, 100, "excellent")
    assert getBestApartment([worst, best]) == best.getApartmentDetails()
    assert getWorstApartment([worst, best]) == worst.getApartmentDetails()


def test_affordable_apartments():
    cheapest = Apartment(900, 400, "bad")
    at_budget = Apartment(1000, 100, "average")
    over_budget = Apartment(1200, 200, "excellent")
    apartments = [over_budget, at_budget, cheapest]

    assert getAffordableApartments(apartments, 1000) == "\n".join(
        [cheapest.getApartmentDetails(), at_budget.getApartmentDetails()]
    )
    assert getAffordableApartments(apartments, 899) == ""
