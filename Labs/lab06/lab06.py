from Apartment import Apartment


def mergesort(apartmentList):
    # Sorts apartmentList in place, best to worst. O(n log n).
    if len(apartmentList) > 1:
        mid = len(apartmentList) // 2
        left = apartmentList[:mid]
        right = apartmentList[mid:]

        mergesort(left)
        mergesort(right)

        i = j = k = 0
        while i < len(left) and j < len(right):
            # take from right only if strictly better -> keeps sort stable
            if right[j] < left[i]:
                apartmentList[k] = right[j]
                j += 1
            else:
                apartmentList[k] = left[i]
                i += 1
            k += 1

        while i < len(left):
            apartmentList[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            apartmentList[k] = right[j]
            j += 1
            k += 1


def ensureSortedAscending(apartmentList):
    for i in range(len(apartmentList) - 1):
        if apartmentList[i] > apartmentList[i + 1]:
            return False
    return True


def getBestApartment(apartmentList):
    mergesort(apartmentList)
    return apartmentList[0].getApartmentDetails()


def getWorstApartment(apartmentList):
    mergesort(apartmentList)
    return apartmentList[-1].getApartmentDetails()


def getAffordableApartments(apartmentList, budget):
    mergesort(apartmentList)
    affordable = [a.getApartmentDetails() for a in apartmentList
                  if a.getRent() <= budget]
    return "\n".join(affordable)
