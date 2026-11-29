"""Common geometry and lane association (original Cells 5, 11, 15, 17).
Function bodies extracted from the research notebook; imports consolidated.
"""
from collections import deque
import numpy as np

DT = 0.1
OBS_LEN = 50
FUTURE_LEN = 60
CURRENT_TIMESTEP = OBS_LEN - 1

def wrap_angle(theta):

    return (
        theta + np.pi
    ) % (
        2.0 * np.pi
    ) - np.pi

def target_basis(theta_target):

    theta_target = float(
        theta_target
    )

    e_parallel = np.array([
        np.cos(theta_target),
        np.sin(theta_target),
    ])

    e_perp = np.array([
        -np.sin(theta_target),
        np.cos(theta_target),
    ])

    return (
        e_parallel,
        e_perp,
    )

def relative_geometry(
    target_xy,
    agent_xy,
    theta_target,
):

    target_xy = np.asarray(
        target_xy,
        dtype=float,
    )

    agent_xy = np.asarray(
        agent_xy,
        dtype=float,
    )

    assert target_xy.shape == (2,)
    assert agent_xy.shape == (2,)

    e_parallel, e_perp = (
        target_basis(
            theta_target
        )
    )

    delta_p = (
        agent_xy
        -
        target_xy
    )

    d_parallel = float(
        delta_p @ e_parallel
    )

    d_perp = float(
        delta_p @ e_perp
    )

    return {
        "d_parallel":
            d_parallel,

        "d_perp":
            d_perp,

        "euclidean_distance":
            float(
                np.linalg.norm(
                    delta_p
                )
            ),
    }

def velocity_components(
    velocity_xy,
    theta_target,
):

    velocity_xy = np.asarray(
        velocity_xy,
        dtype=float,
    )

    assert velocity_xy.shape == (2,)

    e_parallel, e_perp = (
        target_basis(
            theta_target
        )
    )

    return {
        "v_parallel":
            float(
                velocity_xy
                @ e_parallel
            ),

        "v_perp":
            float(
                velocity_xy
                @ e_perp
            ),

        "speed":
            float(
                np.linalg.norm(
                    velocity_xy
                )
            ),
    }

def point_to_polyline_distance(
    point_xy,
    polyline_xy,
):

    point_xy = np.asarray(
        point_xy,
        dtype=float,
    )

    polyline_xy = np.asarray(
        polyline_xy,
        dtype=float,
    )

    assert point_xy.shape == (2,)
    assert (
        polyline_xy.ndim == 2
        and polyline_xy.shape[1] == 2
        and len(polyline_xy) >= 2
    )

    starts = polyline_xy[:-1]
    ends = polyline_xy[1:]

    segments = (
        ends - starts
    )

    lengths_sq = np.sum(
        segments ** 2,
        axis=1,
    )

    rel = (
        point_xy[None, :]
        - starts
    )

    # Projection parameter onto each line segment
    t = np.zeros(
        len(segments),
        dtype=float,
    )

    valid = (
        lengths_sq > 1e-12
    )

    t[valid] = (
        np.sum(
            rel[valid]
            *
            segments[valid],
            axis=1,
        )
        /
        lengths_sq[valid]
    )

    t = np.clip(
        t,
        0.0,
        1.0,
    )

    projections = (
        starts
        +
        t[:, None]
        *
        segments
    )

    distances = np.linalg.norm(
        projections
        -
        point_xy[None, :],
        axis=1,
    )

    return float(
        distances.min()
    )

def build_lane_graph(
    map_data,
):

    raw_lanes = (
        map_data[
            "lane_segments"
        ]
    )

    assert isinstance(
        raw_lanes,
        dict,
    )

    lane_graph = {}


    for raw_key, lane in (
        raw_lanes.items()
    ):

        lane_id = str(
            lane.get(
                "id",
                raw_key,
            )
        )


        # ----------------------------------------------------
        # Centerline
        # ----------------------------------------------------

        centerline = np.array(
            [
                [
                    float(p["x"]),
                    float(p["y"]),
                ]
                for p in lane[
                    "centerline"
                ]
            ],
            dtype=float,
        )

        assert (
            centerline.ndim == 2
            and centerline.shape[1] == 2
            and len(centerline) >= 2
        )


        # ----------------------------------------------------
        # Normalize topology IDs
        # ----------------------------------------------------

        predecessors = [
            str(x)
            for x in lane.get(
                "predecessors",
                [],
            )
        ]

        successors = [
            str(x)
            for x in lane.get(
                "successors",
                [],
            )
        ]


        left_neighbor = (
            lane.get(
                "left_neighbor_id"
            )
        )

        if left_neighbor is not None:
            left_neighbor = str(
                left_neighbor
            )


        right_neighbor = (
            lane.get(
                "right_neighbor_id"
            )
        )

        if right_neighbor is not None:
            right_neighbor = str(
                right_neighbor
            )


        # ----------------------------------------------------
        # Canonical lane node
        # ----------------------------------------------------

        lane_graph[
            lane_id
        ] = {

            "lane_id":
                lane_id,

            "centerline":
                centerline,

            "lane_type":
                str(
                    lane.get(
                        "lane_type",
                        "UNKNOWN",
                    )
                ),

            "is_intersection":
                bool(
                    lane.get(
                        "is_intersection",
                        False,
                    )
                ),

            "predecessors":
                predecessors,

            "successors":
                successors,

            "left_neighbor_id":
                left_neighbor,

            "right_neighbor_id":
                right_neighbor,
        }


    return lane_graph

def nearest_lane(
    point_xy,
    lane_graph,
    lane_types=None,
):

    best_lane_id = None
    best_distance = np.inf


    if lane_types is not None:

        allowed_types = set(
            str(x)
            for x in lane_types
        )

    else:

        allowed_types = None


    for lane_id, lane in (
        lane_graph.items()
    ):

        if (
            allowed_types is not None
            and lane["lane_type"]
            not in allowed_types
        ):
            continue


        distance = (
            point_to_polyline_distance(
                point_xy,
                lane["centerline"],
            )
        )


        if distance < best_distance:

            best_distance = distance
            best_lane_id = lane_id


    return (
        best_lane_id,
        float(best_distance),
    )

def successor_hops(
    start_lane_id,
    end_lane_id,
    lane_graph,
):

    if (
        start_lane_id is None
        or end_lane_id is None
    ):
        return None


    start_lane_id = str(
        start_lane_id
    )

    end_lane_id = str(
        end_lane_id
    )


    if (
        start_lane_id
        not in lane_graph
        or end_lane_id
        not in lane_graph
    ):
        return None


    if (
        start_lane_id
        ==
        end_lane_id
    ):
        return 0


    queue = deque(
        [
            (
                start_lane_id,
                0,
            )
        ]
    )

    visited = {
        start_lane_id
    }


    while queue:

        lane_id, hops = (
            queue.popleft()
        )


        for next_lane in (
            lane_graph[
                lane_id
            ]["successors"]
        ):

            next_lane = str(
                next_lane
            )

            if (
                next_lane
                ==
                end_lane_id
            ):
                return (
                    hops + 1
                )


            if (
                next_lane
                in lane_graph
                and next_lane
                not in visited
            ):

                visited.add(
                    next_lane
                )

                queue.append(
                    (
                        next_lane,
                        hops + 1,
                    )
                )


    return None

def predecessor_hops(
    start_lane_id,
    end_lane_id,
    lane_graph,
):

    if (
        start_lane_id is None
        or end_lane_id is None
    ):
        return None


    start_lane_id = str(
        start_lane_id
    )

    end_lane_id = str(
        end_lane_id
    )


    if (
        start_lane_id
        not in lane_graph
        or end_lane_id
        not in lane_graph
    ):
        return None


    if (
        start_lane_id
        ==
        end_lane_id
    ):
        return 0


    queue = deque(
        [
            (
                start_lane_id,
                0,
            )
        ]
    )

    visited = {
        start_lane_id
    }


    while queue:

        lane_id, hops = (
            queue.popleft()
        )


        for next_lane in (
            lane_graph[
                lane_id
            ]["predecessors"]
        ):

            next_lane = str(
                next_lane
            )

            if (
                next_lane
                ==
                end_lane_id
            ):
                return (
                    hops + 1
                )


            if (
                next_lane
                in lane_graph
                and next_lane
                not in visited
            ):

                visited.add(
                    next_lane
                )

                queue.append(
                    (
                        next_lane,
                        hops + 1,
                    )
                )


    return None

def lateral_neighbor_relation(
    lane_a,
    lane_b,
    lane_graph,
):

    if (
        lane_a is None
        or lane_b is None
    ):
        return None


    lane_a = str(
        lane_a
    )

    lane_b = str(
        lane_b
    )


    if (
        lane_a not in lane_graph
    ):
        return None


    node = lane_graph[
        lane_a
    ]


    if (
        node[
            "left_neighbor_id"
        ]
        ==
        lane_b
    ):
        return "left"


    if (
        node[
            "right_neighbor_id"
        ]
        ==
        lane_b
    ):
        return "right"


    return None

def raw_polyline_to_xy(raw_points):

    if raw_points is None:
        return None

    pts = []

    for p in raw_points:

        if isinstance(p, dict):

            if "x" in p and "y" in p:

                pts.append([
                    float(p["x"]),
                    float(p["y"]),
                ])

        else:

            arr = np.asarray(
                p,
                dtype=float,
            ).reshape(-1)

            if len(arr) >= 2:

                pts.append([
                    arr[0],
                    arr[1],
                ])

    if len(pts) < 2:
        return None

    return np.asarray(
        pts,
        dtype=float,
    )

def lane_segment_to_polygon(
    lane_segment,
):

    left = raw_polyline_to_xy(
        lane_segment[
            "left_lane_boundary"
        ]
    )

    right = raw_polyline_to_xy(
        lane_segment[
            "right_lane_boundary"
        ]
    )

    if left is None or right is None:
        return None


    # Determine whether right boundary has the
    # same longitudinal direction as left boundary.

    same_direction_cost = (
        np.linalg.norm(
            left[0] - right[0]
        )
        +
        np.linalg.norm(
            left[-1] - right[-1]
        )
    )

    opposite_direction_cost = (
        np.linalg.norm(
            left[0] - right[-1]
        )
        +
        np.linalg.norm(
            left[-1] - right[0]
        )
    )


    if (
        opposite_direction_cost
        <
        same_direction_cost
    ):

        right = right[::-1]


    # Polygon:
    # left boundary forward
    # + right boundary backward

    polygon = np.vstack([
        left,
        right[::-1],
    ])

    return polygon

def point_to_segment_distance(
    point,
    a,
    b,
):

    point = np.asarray(
        point,
        dtype=float,
    )

    a = np.asarray(
        a,
        dtype=float,
    )

    b = np.asarray(
        b,
        dtype=float,
    )

    ab = b - a

    denom = np.dot(
        ab,
        ab,
    )

    if denom <= 1e-12:

        return float(
            np.linalg.norm(
                point - a
            )
        )


    t = np.dot(
        point - a,
        ab,
    ) / denom

    t = np.clip(
        t,
        0.0,
        1.0,
    )

    projection = (
        a + t * ab
    )

    return float(
        np.linalg.norm(
            point - projection
        )
    )

def point_to_polygon_boundary_distance(
    point,
    polygon,
):

    distances = []

    n = len(
        polygon
    )

    for i in range(n):

        a = polygon[i]

        b = polygon[
            (i + 1) % n
        ]

        distances.append(
            point_to_segment_distance(
                point,
                a,
                b,
            )
        )

    return float(
        min(distances)
    )

def point_in_polygon(
    point,
    polygon,
):

    x, y = point

    # Treat points essentially on boundary as inside.
    if (
        point_to_polygon_boundary_distance(
            point,
            polygon,
        )
        <=
        1e-6
    ):
        return True


    inside = False

    n = len(
        polygon
    )

    j = n - 1


    for i in range(n):

        xi, yi = polygon[i]
        xj, yj = polygon[j]

        crosses = (
            (yi > y)
            !=
            (yj > y)
        )

        if crosses:

            x_intersection = (
                (xj - xi)
                *
                (y - yi)
                /
                (
                    yj - yi
                    + 1e-15
                )
                +
                xi
            )

            if x < x_intersection:
                inside = not inside

        j = i


    return inside

def build_vehicle_lane_polygons(
    map_data,
):

    lane_segments = (
        map_data[
            "lane_segments"
        ]
    )

    polygons = {}


    if isinstance(
        lane_segments,
        dict,
    ):

        iterator = (
            lane_segments.items()
        )

    else:

        iterator = [
            (
                str(seg["id"]),
                seg,
            )
            for seg in lane_segments
        ]


    for lane_id, seg in iterator:

        lane_type = str(
            seg[
                "lane_type"
            ]
        ).upper()


        if lane_type != "VEHICLE":
            continue


        polygon = (
            lane_segment_to_polygon(
                seg
            )
        )

        centerline = (
            raw_polyline_to_xy(
                seg[
                    "centerline"
                ]
            )
        )


        if (
            polygon is None
            or
            centerline is None
        ):
            continue


        polygons[
            str(lane_id)
        ] = {

            "polygon":
                polygon,

            "centerline":
                centerline,
        }


    return polygons

def build_vehicle_lane_polygons_fast(
    map_data,
):

    base = build_vehicle_lane_polygons(
        map_data
    )

    output = {}


    for lane_id, lane_data in (
        base.items()
    ):

        poly = lane_data[
            "polygon"
        ]

        output[
            lane_id
        ] = {

            "polygon":
                poly,

            "centerline":
                lane_data[
                    "centerline"
                ],

            "xmin":
                float(
                    poly[:, 0].min()
                ),

            "xmax":
                float(
                    poly[:, 0].max()
                ),

            "ymin":
                float(
                    poly[:, 1].min()
                ),

            "ymax":
                float(
                    poly[:, 1].max()
                ),
        }


    return output

def containment_first_lane_assignment(
    point_xy,
    vehicle_lane_polygons,
):

    point_xy = np.asarray(
        point_xy,
        dtype=float,
    )

    x = float(
        point_xy[0]
    )

    y = float(
        point_xy[1]
    )


    containing = []


    for lane_id, lane_data in (
        vehicle_lane_polygons.items()
    ):

        # Cheap bounding-box rejection
        if (
            x < lane_data["xmin"]
            or
            x > lane_data["xmax"]
            or
            y < lane_data["ymin"]
            or
            y > lane_data["ymax"]
        ):
            continue


        if not point_in_polygon(
            point_xy,
            lane_data[
                "polygon"
            ],
        ):
            continue


        centerline_distance = (
            point_to_polyline_distance(
                point_xy,
                lane_data[
                    "centerline"
                ],
            )
        )


        containing.append(
            (
                str(lane_id),
                float(
                    centerline_distance
                ),
            )
        )


    if len(
        containing
    ) == 0:

        return {

            "lane_valid":
                False,

            "lane_id":
                None,

            "lane_centerline_distance":
                np.nan,

            "num_containing_lanes":
                0,
        }


    containing = sorted(
        containing,
        key=lambda x: x[1],
    )


    best_lane_id, best_distance = (
        containing[0]
    )


    return {

        "lane_valid":
            True,

        "lane_id":
            best_lane_id,

        "lane_centerline_distance":
            best_distance,

        "num_containing_lanes":
            len(
                containing
            ),
    }
