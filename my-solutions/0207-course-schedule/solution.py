class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        edges = defaultdict(list)
        indeg = [0] * numCourses

        for course, prereq in prerequisites:
            indeg[course] += 1
            edges[prereq].append(course)
        
        queue = deque([])
        for i in range(numCourses):
            if indeg[i] == 0:
                queue.append(i)
        
        order = []
        while len(queue) > 0:
            prereq = queue.popleft()
            for course in edges[prereq]:
                indeg[course] -= 1
                if indeg[course] == 0:
                    queue.append(course)
            order.append(prereq)
        
        return len(order) == numCourses
