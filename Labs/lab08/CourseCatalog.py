from CourseCatalogNode import CourseCatalogNode


class CourseCatalog:
    def __init__(self):
        self.root = None

    # ---------- helpers ----------
    def _find(self, department, courseId):
        key = (department.upper(), courseId)
        current = self.root
        while current is not None:
            currentKey = (current.department, current.courseId)
            if key == currentKey:
                return current
            elif key < currentKey:
                current = current.left
            else:
                current = current.right
        return None

    def _inOrder(self, node):
        if node is None:
            return ""
        return self._inOrder(node.left) + str(node) + self._inOrder(node.right)

    def _preOrder(self, node):
        if node is None:
            return ""
        return str(node) + self._preOrder(node.left) + self._preOrder(node.right)

    def _postOrder(self, node):
        if node is None:
            return ""
        return self._postOrder(node.left) + self._postOrder(node.right) + str(node)

    def _count(self, node, counts):
        if node is None:
            return
        self._count(node.left, counts)
        counts[node.department] = counts.get(node.department, 0) + 1
        self._count(node.right, counts)

    # ---------- required methods ----------
    def addCourse(self, department, courseId, courseName, lecture, sections):
        newNode = CourseCatalogNode(department, courseId, courseName, lecture, sections)
        if self.root is None:
            self.root = newNode
            return True

        key = (newNode.department, newNode.courseId)
        current = self.root
        while True:
            currentKey = (current.department, current.courseId)
            if key == currentKey:
                return False
            elif key < currentKey:
                if current.left is None:
                    current.left = newNode
                    newNode.parent = current
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = newNode
                    newNode.parent = current
                    return True
                current = current.right

    def addSection(self, department, courseId, section):
        node = self._find(department, courseId)
        if node is None:
            return False
        node.sections.append(section)
        return True

    def inOrder(self):
        return self._inOrder(self.root)

    def preOrder(self):
        return self._preOrder(self.root)

    def postOrder(self):
        return self._postOrder(self.root)

    def getAttendableSections(self, department, courseId, availableDay, availableTime):
        node = self._find(department, courseId)
        if node is None:
            return ""
        result = ""
        for section in node.sections:
            # every day the section meets must be one of the available days
            dayOk = all(d in availableDay for d in section.day)
            timeOk = (section.time[0] >= availableTime[0]
                      and section.time[1] <= availableTime[1])
            if dayOk and timeOk:
                result += str(section) + "\n"
        return result

    def countCoursesByDepartment(self):
        counts = {}
        self._count(self.root, counts)
        return counts