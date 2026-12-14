# implemented core bfs logic without implementing neighboring hexagon centre geometry

import json
from collections import deque

class Layout_solver:
    def __init__(self, data):
        self.care_areas = data["care_areas"]
        self.side = data["side"]    
        self.coverage_target = data["coverage_target"]
        self.centres = []
        

    def find_centres(self):
        # representing centre of each care area as a node in graph

        for area in care_areas:
            x = area[0]
            y = area[1]
            w = area[2]
            h = area[3]

            xmin = x
            xmax = x+w
            ymin = y-h
            ymax = y

            # average centre of care area
            centre = [(xmin + xmax)/2, (ymin+ymax)/2]

            # find vertices of care area
            vertices.append([[xmin, ymax], [xmax, ymax], [xmax, ymin], [xmin, ymin]])
            centres.append(centre)

            self.centres = centres
            self.vertices = vertices

    def place_hexagons(self):
        centres = self.centres
        vertices = self.vertices

        for i in range(len(centres)):
            # for each care area centre placed as first hexagon of that care area
            self.expand_outward(centre[i], vertices[i])

    def expand_outward(self, centre, vertices):
        # core bfs logic implementation
        q = deque()

            q.append(centre[i])

            while q:
                curr = q.popleft()

                # find all six neighboring hexagons centre
                # if it lies inside care area, push it to queue for processing
                # add curr to output file

f = open("Milestone1_input.json", "r")
data = json.load(f)

# for each test cast, layout_solver object writes hexagons centres on to output file
for test_case in data:
    ls = Layout_solver(test_case)
    ls.find_centres()
    ls.place_hexagons()
