import json
import math
from collections import deque


class Layout_solver:
    def __init__(self, data):
        self.care_areas = data["care_areas"]
        self.side = data["side"]
        self.coverage_target = data["coverage_target"]
        self.centres = []
        self.vertices = []
        self.sqrt3 = math.sqrt(3)
        self.placed_hexagons = []
        self.global_vis = set()
        self.origin = None

    def find_centres_of_care_areas(self):
        centres = []
        vertices = []
        for area in self.care_areas:
            x, y, w, h = area[0], area[1], area[2], area[3]

            xmin = x
            xmax = x + w
            ymin = y
            ymax = y + h

            centre = [(xmin + xmax) / 2.0, (ymin + ymax) / 2.0]
            vertices.append([[xmin, ymax], [xmax, ymax], [xmax, ymin], [xmin, ymin]])
            centres.append(centre)

        self.centres = centres
        self.vertices = vertices
        if self.centres:
            self.origin = (self.centres[0][0], self.centres[0][1])

    def place_hexagons(self):
        # core hexagon tiling logic
        self.placed_hexagons = []
        self.global_vis = set()

        for i in range(len(self.centres)):
            # for each care area, try expanding from centre
            self.expand_outward(self.centres[i], self.vertices[i])

    def expand_outward(self, centre, vertices):
        # core BFS logic
        self.current_area_vertices = vertices
        q = deque()
        vis = set()

        snapped_start = self._snap_to_global_grid(centre[0], centre[1])
        start_key = self._grid_key(snapped_start)
        exact_start = self._grid_point_from_key(start_key)

        q.append(start_key)
        vis.add(start_key)

        while q:
            curr_key = q.popleft()
            curr = self._grid_point_from_key(curr_key)

            if self.is_inside_care_area(curr) and curr_key not in self.global_vis:
                self.global_vis.add(curr_key)
                self.placed_hexagons.append([round(curr[0], 6), round(curr[1], 6)])

            hex_vertices = self.generate_vertices(curr)

            for i in range(len(hex_vertices)):
                v_a = hex_vertices[i]
                v_b = hex_vertices[(i + 1) % len(hex_vertices)]

                adj_centre = self.generate_neighbouring_centre(v_a, v_b)
                adj_key = self._grid_key(adj_centre)
                exact_adj = self._grid_point_from_key(adj_key)

                if self.is_inside_care_area(exact_adj) and adj_key not in vis:
                    vis.add(adj_key)
                    q.append(adj_key)

    def is_inside_care_area(self, centre):
        # checks if centre is inside care area 
        xmin = self.current_area_vertices[0][0]
        xmax = self.current_area_vertices[1][0]
        ymin = self.current_area_vertices[2][1]
        ymax = self.current_area_vertices[0][1]

        eps = 1e-7
        r_xmin = xmin + eps
        r_xmax = xmax - eps
        r_ymin = ymin + eps
        r_ymax = ymax - eps

        if r_xmin > r_xmax or r_ymin > r_ymax:
            r_xmin, r_xmax, r_ymin, r_ymax = xmin, xmax, ymin, ymax

        cx, cy = centre
        a = self.side
        h_half = (self.sqrt3 * a) / 2.0

        # bounding box check
        if cx + a < r_xmin or cx - a > r_xmax:
            return False
        if cy + h_half < r_ymin or cy - h_half > r_ymax:
            return False

        nx = self.sqrt3 / 2.0
        ny = 0.5

        rect_corners = [
            (r_xmin, r_ymin),
            (r_xmax, r_ymin),
            (r_xmax, r_ymax),
            (r_xmin, r_ymax),
        ]

        hex_proj1 = cx * nx + cy * ny
        rect_projs1 = [px * nx + py * ny for px, py in rect_corners]
        if max(rect_projs1) < hex_proj1 - h_half or min(rect_projs1) > hex_proj1 + h_half:
            return False

        # axis 
        hex_proj2 = cx * nx - cy * ny
        rect_projs2 = [px * nx - py * ny for px, py in rect_corners]
        if max(rect_projs2) < hex_proj2 - h_half or min(rect_projs2) > hex_proj2 + h_half:
            return False

        return True

    def generate_neighbouring_centre(self, vertex_a, vertex_b):
        mid_x = (vertex_a[0] + vertex_b[0]) / 2.0
        mid_y = (vertex_a[1] + vertex_b[1]) / 2.0

        dx = vertex_b[0] - vertex_a[0]
        dy = vertex_b[1] - vertex_a[1]

        apothem_factor = self.sqrt3 / 2.0
        adj_x = mid_x + (dy * apothem_factor)
        adj_y = mid_y - (dx * apothem_factor)

        return (adj_x, adj_y)

    def generate_vertices(self, centre):
        a = self.side
        x, y = centre
        dx = a / 2.0
        dy = (self.sqrt3 * a) / 2.0

        return [
            (x + a, y),
            (x + dx, y + dy),
            (x - dx, y + dy),
            (x - a, y),
            (x - dx, y - dy),
            (x + dx, y - dy),
        ]


with open("Milestone1_input.json", "r") as f:
    data = json.load(f)

all_outputs = []
for test_case in data:
    ls = Layout_solver(test_case)
    ls.find_centres_of_care_areas()
    ls.place_hexagons()
    all_outputs.append(ls.placed_hexagons)

with open("Milestone1_output.json", "w") as out_file:
    json.dump(all_outputs, out_file, indent=4)
