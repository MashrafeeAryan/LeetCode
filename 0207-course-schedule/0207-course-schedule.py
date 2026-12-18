class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        """
        U: we are trying to figure otu if we can numCourse while making sure we meet all prereqs
        inputs numCourse, the numbers of coruses we ened tot ake
        prerew = [course you want take, prerew of the course]
        we will true if the numebrs of coruses we take adds up to numcoruses. 
        
        visited = [0] * numCourses #0 unvisited
        #1 visiting
        #2 done
        def recursion(course):
            if course not in prereq_dict:
                # does have any prereqs`
                visited[course] = 2
                return True
            
            if visited[course] == 1:
                return False
            
            if visited[course] == 2:
                return True
            
            visited[course] = 1 

            for c in prereq_dict[course]:
                if not recursion(c):
                    return False
            visited[course] = 2
            return True
            
            
            
        prereq_dict = defaultdict(list)
        for course, prereq in prerequisitires:
            prereq_dict[course].append(prereq)

        for num in range(numCourses):




        """
        visited = [0] * numCourses #0 unvisited
        #1 visiting
        #2 done
        def recursion(course):
            if course not in prereq_dict:
                # does have any prereqs`
                visited[course] = 2
                return True
            
            if visited[course] == 1:
                return False
            
            if visited[course] == 2:
                return True
            
            visited[course] = 1 

            for c in prereq_dict[course]:
                if not recursion(c):
                    return False
            visited[course] = 2
            return True
            
            
            
        prereq_dict = defaultdict(list)
        for course, prereq in prerequisites:
            prereq_dict[course].append(prereq)

        for num in range(numCourses):
            if not recursion(num):
                return False
        
        return True



    