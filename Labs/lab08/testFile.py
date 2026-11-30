from CourseCatalog import CourseCatalog
from CourseCatalogNode import CourseCatalogNode
from Event import Event


def test_event():
    event = Event("TR", (930, 1045), "phelps 1508")
    assert event.day == "TR"
    assert event.time == (930, 1045)
    assert event.location == "PHELPS 1508"
    assert str(event) == "TR 09:30 - 10:45, PHELPS 1508"
    assert event == Event("TR", (930, 1045), "PHELPS 1508")
    assert not (event == Event("MW", (930, 1045), "phelps 1508"))
    assert not (event == Event("TR", (930, 1050), "phelps 1508"))
    assert not (event == Event("TR", (930, 1045), "phelps 1509"))


def test_course_node():
    lecture = Event("TR", (930, 1045), "phelps 1508")
    section = Event("W", (800, 850), "north hall")
    node = CourseCatalogNode("cmpsc", 9, "Python", lecture, [section])

    assert (node.department, node.courseId, node.courseName) == ("CMPSC", 9, "PYTHON")
    assert node.lecture == lecture
    assert node.sections == [section]
    assert node.parent is node.left is node.right is None
    assert str(node) == (
        "CMPSC 9: PYTHON\n"
        " * Lecture: TR 09:30 - 10:45, PHELPS 1508\n"
        " + Section: W 08:00 - 08:50, NORTH HALL\n"
    )


def test_empty_catalog():
    catalog = CourseCatalog()
    assert catalog.root is None
    assert catalog.inOrder() == catalog.preOrder() == catalog.postOrder() == ""
    assert catalog.countCoursesByDepartment() == {}
    assert catalog.getAttendableSections("CMPSC", 9, "W", (900, 1100)) == ""


def test_courses_and_traversals():
    catalog = CourseCatalog()
    lecture = Event("TR", (930, 1045), "phelps 1508")
    assert catalog.addCourse("cmpsc", 9, "Python", lecture, []) is True
    assert catalog.addCourse("ART", 150, "Painting", lecture, []) is True
    assert catalog.addCourse("CMPSC", 100, "Algorithms", lecture, []) is True
    assert catalog.addCourse("cMpSc", 100, "Duplicate", lecture, []) is False

    root = catalog.root
    assert (root.department, root.courseId) == ("CMPSC", 9)
    assert (root.left.department, root.left.courseId) == ("ART", 150)
    assert (root.right.department, root.right.courseId) == ("CMPSC", 100)
    assert root.left.parent is root.right.parent is root

    lecture_line = " * Lecture: TR 09:30 - 10:45, PHELPS 1508\n"
    python = "CMPSC 9: PYTHON\n" + lecture_line
    painting = "ART 150: PAINTING\n" + lecture_line
    algorithms = "CMPSC 100: ALGORITHMS\n" + lecture_line
    assert catalog.inOrder() == painting + python + algorithms
    assert catalog.preOrder() == python + painting + algorithms
    assert catalog.postOrder() == painting + algorithms + python
    assert catalog.countCoursesByDepartment() == {"ART": 1, "CMPSC": 2}


def test_sections():
    catalog = CourseCatalog()
    lecture = Event("TR", (930, 1045), "phelps 1508")
    late = Event("W", (1000, 1100), "girvetz")
    early = Event("W", (900, 950), "north hall")
    assert catalog.addCourse("CMPSC", 9, "Python", lecture, [late]) is True
    assert catalog.addSection("cmpsc", 9, early) is True
    assert catalog.root.sections == [late, early]
    assert catalog.addSection("CMPSC", 99, early) is False

    assert catalog.addSection("CMPSC", 9, Event("F", (900, 950), "wrong day")) is True
    assert catalog.addSection("CMPSC", 9, Event("W", (850, 950), "starts early")) is True
    assert catalog.addSection("CMPSC", 9, Event("W", (1030, 1120), "ends late")) is True
    assert catalog.getAttendableSections("cmpsc", 9, "W", (900, 1100)).splitlines() == [
        "W 10:00 - 11:00, GIRVETZ",
        "W 09:00 - 09:50, NORTH HALL",
    ]
    assert catalog.getAttendableSections("CMPSC", 9, "M", (0, 2359)) == ""
