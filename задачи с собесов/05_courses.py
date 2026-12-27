
from collections import deque


class Solution:
    def canFinish(self, numCourses, prerequisites):
        graph = [[] for _ in range(numCourses)]
        degree = [0] * numCourses
        for course, before in prerequisites:
            graph[before].append(course)
            degree[course] += 1

        queue = deque(i for i in range(numCourses) if degree[i] == 0)
        done = 0
        while queue:
            course = queue.popleft()
            done += 1
            for other in graph[course]:
                degree[other] -= 1
                if degree[other] == 0:
                    queue.append(other)
        return done == numCourses


if __name__ == "__main__":
    s = Solution()
    print(s.canFinish(4, [[1, 0], [2, 1], [3, 2]]))
    print(s.canFinish(3, [[1, 0], [2, 1], [0, 2]]))
