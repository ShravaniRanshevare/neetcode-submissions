class Solution:
    def smallestChair(self, times: List[List[int]], targetFriend: int) -> int:
        target_arrival = times[targetFriend][0]
        times.sort()

        available = []
        leaving = []
        next_chair = 0

        for arrival, leave in times:
            while leaving and leaving[0][0] <= arrival:
                _, chair = heapq.heappop(leaving)
                heapq.heappush(available, chair)

            if available:
                chair = heapq.heappop(available)
            else:
                chair = next_chair
                next_chair += 1

            if arrival == target_arrival:
                return chair

            heapq.heappush(leaving, (leave, chair))

        return -1