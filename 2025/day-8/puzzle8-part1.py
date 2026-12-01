import numpy as np
import time

def get_input():
    junctionCoordList = []
    with open("finput.txt","r") as file:
        for line in file:
            line = line.strip("\n")
            xCoord = int(line.split(",")[0])
            yCoord = int(line.split(",")[1])
            zCoord = int(line.split(",")[2])
            junctionCoordList.append([xCoord,yCoord,zCoord])
        file.close()
        return junctionCoordList

def calculate_distance(point1, point2):
    distance = np.sqrt( pow(abs(point1[0] - point2[0]),2) + pow(abs(point1[1] - point2[1]),2) + pow(abs(point1[2] - point2[2]),2))
    return distance

def find_closest_junction(point, junctionCoordList):
    closestJunctionCoords = []
    closestJunctionDist = None
    for junction in junctionCoordList
        distance = calculate_distance(point, junctionCoordList)
        if closestJunctionDist == None:
            closestJunctionDist = distance
            closestJunctionCoords = junction
        elif closestJunctionDist > distance:
            closestJunctionDist = distance
            closestJunctionCoords = junction

        return closestJunctionDist, closestJunctionCoords

# def find_circuits(junctionCoordList):
#     for junctionUnderTest in junctionCoordList:
#         for compJunction in junctionCoordList:





def main():
    junctionCoordList = get_input()
    distance = calculate_distance(junctionCoordList[0], junctionCoordList[1])

    return 0



starTime = time.time()
main()
endTime = time.time()
print(f"Runtime: {endTime - starTime}")
