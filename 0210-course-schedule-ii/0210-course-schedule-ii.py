class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        """
        U: we are trying the order of courses we need to take based on prereqs
        input: numocurses, preqres an array of [current, prereq]
        Edge cases:
        any order 
        return an empty array
        if len(final answer) < numCourses
        or if there is cycle where we cant complete a course because
        Create a dict with courss as key and prereqs a s list of values
        """
        #recursion fucntion
        visited = [0] * numCourses
        # 0 is the unvisited
        # 1 is visting
        # 2 is visted or done finsihed the corue
        result = []
        prereq_dict = defaultdict(list)
        for course, prereq in prerequisites:
            prereq_dict[course].append(prereq)

        def recursion(course):
            if course not in prereq_dict and visited[course] != 2:
                result.append(course)
                visited[course] = 2
                return True
            
            if visited[course] == 1:
                return False
            
            if visited[course] == 2:
                return True
            
            visited[course]= 1

            for c in prereq_dict[course]:
                if not recursion(c):
                    return False

            visited[course] = 2
            result.append(course)
            return True
        
       
        
        #we need a way 
        for num in range(numCourses):
            if not recursion(num):
                return []
        
        return result
