from heapq import heappush, heappop


class Solution:
    def minMeetingRooms(self, intervals):
        ends = []
        rooms = 0
        for start, end in sorted(intervals):
            # Комната свободна уже в момент окончания встречи.
            while ends and ends[0] <= start:
                heappop(ends)
            heappush(ends, end)
            rooms = max(rooms, len(ends))
        return rooms


if __name__ == "__main__":
    s = Solution()
    print(s.minMeetingRooms([[0, 30], [5, 10], [15, 20]]))
    print(s.minMeetingRooms([[7, 10], [2, 4]]))
