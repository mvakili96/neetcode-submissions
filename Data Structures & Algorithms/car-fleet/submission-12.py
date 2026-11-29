class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        order = sorted(range(len(position)), key=lambda i:position[i], reverse=False)

        positions = [position[i] for i in order]
        speeds = [speed[i] for i in order]

        stack = []
        for i in range(len(positions)-1,-1,-1):
            time = (target - positions[i])/speeds[i]
            if not stack or time > stack[-1]:
                stack.append(time)

        return len(stack)
