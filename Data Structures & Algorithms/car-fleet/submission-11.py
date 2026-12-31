class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        psMap = {}
        for i in range(len(position)):
            psMap[position[i]] = speed[i]
        psMap = sorted(psMap.items())


        prevFleetTime = 0
        fleets = 1

        while psMap:
            car = psMap.pop()
            pos = car[0]
            vel = car[1]
            time = (target-pos)/vel

            if prevFleetTime == 0:
                prevFleetTime = time
            elif time > prevFleetTime:
                prevFleetTime = time
                fleets += 1

        return fleets