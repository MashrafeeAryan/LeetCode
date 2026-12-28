from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        pre_req = defaultdict(list)

        for course, req in prerequisites:
            pre_req[course].append(req)

        seen = set()
        completed = set()

        def recursion(course):
            if course in seen:
                return False

            if course in completed:
                return True

            seen.add(course)

            for req in pre_req[course]:
                if not recursion(req):
                    return False

            seen.remove(course)
            completed.add(course)

            return True

        for course in range(numCourses):
            if not recursion(course):
                return False

        return True