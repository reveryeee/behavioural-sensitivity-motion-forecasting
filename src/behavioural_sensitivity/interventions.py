"""Trajectory perturbation utilities extracted from Cells 35 and 59.
These are component functions used in protocol development, not end-to-end
unit qualification or full paired-model evaluation. Keep original identifiers.
"""
import numpy as np
import pandas as pd
from .geometry import DT, CURRENT_TIMESTEP

B_59 = 3.0
T_59 = 1.0
DT_59 = 0.1
ALPHAS_59 = [0.25, 0.50, 0.75, 1.00]
W10_TIMESTEPS_59 = list(range(40, 50))
ELAPSED_59 = np.arange(1, 11, dtype=float) * DT_59

def continuous_tail_35(
    agent_hist,
    current_t=CURRENT_TIMESTEP,
):

    agent_hist = (
        agent_hist
        .sort_values("timestep")
        .drop_duplicates(
            subset=["timestep"],
            keep="last",
        )
        .copy()
    )

    available = set(
        agent_hist[
            "timestep"
        ].astype(int)
    )

    tail_ts = []

    t = int(current_t)

    while t in available:

        tail_ts.append(t)
        t -= 1

    tail_ts = sorted(
        tail_ts
    )

    return (
        agent_hist[
            agent_hist[
                "timestep"
            ].isin(tail_ts)
        ]
        .sort_values("timestep")
        .copy()
    )

def build_position_counterfactual_35(
    positions,
    delta_v,
    dt=DT,
    tol=1e-9,
):

    positions = np.asarray(
        positions,
        dtype=float,
    )

    delta_v = np.asarray(
        delta_v,
        dtype=float,
    )


    cf_positions = np.zeros_like(
        positions
    )

    cf_positions[0] = positions[0]


    lost_lengths = []

    geometry_feasible = True


    for j in range(
        1,
        len(positions),
    ):

        displacement = (
            positions[j]
            -
            positions[j - 1]
        )


        original_length = float(
            np.linalg.norm(
                displacement
            )
        )


        lost_length = float(
            0.5
            *
            (
                delta_v[j - 1]
                +
                delta_v[j]
            )
            *
            dt
        )


        if (
            lost_length
            >
            original_length
            +
            tol
        ):

            geometry_feasible = False


        cf_length = max(
            0.0,
            original_length
            -
            lost_length
        )


        if original_length > tol:

            direction = (
                displacement
                /
                original_length
            )

        else:

            direction = np.zeros(
                2,
                dtype=float,
            )

            if lost_length > tol:

                geometry_feasible = False


        cf_positions[j] = (
            cf_positions[j - 1]
            +
            direction
            *
            cf_length
        )


        lost_lengths.append(
            lost_length
        )


    return {

        "cf_positions":
            cf_positions,

        "geometry_feasible":
            geometry_feasible,

        "lost_lengths":
            np.asarray(
                lost_lengths
            ),
    }

def idstr_59(x):

    if pd.isna(x):
        return None

    if isinstance(
        x,
        (
            int,
            np.integer,
        ),
    ):

        return str(
            int(x)
        )

    if isinstance(
        x,
        (
            float,
            np.floating,
        ),
    ):

        if float(x).is_integer():

            return str(
                int(x)
            )

    s = str(x)

    try:

        f = float(s)

        if (
            np.isfinite(f)
            and
            f.is_integer()
        ):

            return str(
                int(f)
            )

    except Exception:
        pass

    return s

def scalar_profiles_59(
    sign,
    alpha,
):

    delta_v = (

        sign
        *
        alpha
        *
        B_59
        *
        ELAPSED_59**2
        /
        (
            2.0
            *
            T_59
        )
    )


    delta_s = (

        sign
        *
        alpha
        *
        B_59
        *
        ELAPSED_59**3
        /
        (
            6.0
            *
            T_59
        )
    )


    return (
        delta_v,
        delta_s,
    )

def local_path_directions_59(
    pos,
    vel,
):

    n = len(
        pos
    )


    directions = np.zeros(
        (
            n,
            2,
        ),
        dtype=float,
    )


    for k in range(
        n
    ):

        if k == 0:

            d = (
                pos[1]
                -
                pos[0]
            )

        else:

            d = (
                pos[k]
                -
                pos[k - 1]
            )


        d_norm = float(
            np.linalg.norm(
                d
            )
        )


        if d_norm > 1e-8:

            directions[
                k
            ] = (
                d
                /
                d_norm
            )

            continue


        v = vel[
            k
        ]


        v_norm = float(
            np.linalg.norm(
                v
            )
        )


        if v_norm > 1e-8:

            directions[
                k
            ] = (
                v
                /
                v_norm
            )

            continue


        # Last fallback: neighboring displacement
        if (
            k + 1
            <
            n
        ):

            d2 = (
                pos[
                    k + 1
                ]
                -
                pos[
                    k
                ]
            )


            d2_norm = float(
                np.linalg.norm(
                    d2
                )
            )


            if d2_norm > 1e-8:

                directions[
                    k
                ] = (
                    d2
                    /
                    d2_norm
                )


    return directions

def intervene_W10_59(
    hist,
    sign,
    alpha,
):

    hist = (
        hist
        .sort_values(
            "timestep"
        )
        .copy()
    )


    expected_ts = set(
        W10_TIMESTEPS_59
    )


    if set(
        hist[
            "timestep"
        ].astype(int)
    ) != expected_ts:

        return None


    pos = (
        hist[
            [
                "position_x",
                "position_y",
            ]
        ]
        .to_numpy(
            dtype=float
        )
    )


    vel = (
        hist[
            [
                "velocity_x",
                "velocity_y",
            ]
        ]
        .to_numpy(
            dtype=float
        )
    )


    speed = np.linalg.norm(
        vel,
        axis=1,
    )


    directions = (
        local_path_directions_59(
            pos,
            vel,
        )
    )


    delta_v, delta_s = (
        scalar_profiles_59(
            sign,
            alpha,
        )
    )


    # ========================================================
    # Modified scalar speed
    # ========================================================

    modified_speed = (
        speed
        +
        delta_v
    )


    speed_feasible = bool(
        np.all(
            modified_speed
            >
            1e-6
        )
    )


    # ========================================================
    # Modified position
    #
    # Direct cumulative along-path offset from each ORIGINAL
    # state; therefore no t39 anchor is required.
    # ========================================================

    modified_pos = (

        pos

        +

        delta_s[
            :,
            None
        ]
        *
        directions
    )


    # ========================================================
    # Modified velocity
    #
    # Preserve original velocity direction where possible.
    # Otherwise use local path direction.
    # ========================================================

    modified_vel = np.zeros_like(
        vel
    )


    for k in range(
        len(
            vel
        )
    ):

        v_norm = float(
            speed[
                k
            ]
        )


        if v_norm > 1e-8:

            v_dir = (
                vel[
                    k
                ]
                /
                v_norm
            )

        else:

            v_dir = (
                directions[
                    k
                ]
            )


        modified_vel[
            k
        ] = (

            modified_speed[
                k
            ]

            *
            v_dir
        )


    # ========================================================
    # Geometry sanity
    #
    # Compare every modified interval against its ORIGINAL
    # forward direction.
    #
    # Positive forward projection means the intervention did
    # not reverse the local trajectory.
    # ========================================================

    original_steps = (
        pos[
            1:
        ]
        -
        pos[
            :-1
        ]
    )


    modified_steps = (
        modified_pos[
            1:
        ]
        -
        modified_pos[
            :-1
        ]
    )


    forward_projections = []


    for k in range(
        len(
            original_steps
        )
    ):

        original_norm = float(
            np.linalg.norm(
                original_steps[
                    k
                ]
            )
        )


        if original_norm > 1e-8:

            original_dir = (

                original_steps[
                    k
                ]

                /
                original_norm
            )

        else:

            original_dir = (
                directions[
                    k + 1
                ]
            )


        projection = float(
            np.dot(
                modified_steps[
                    k
                ],
                original_dir,
            )
        )


        forward_projections.append(
            projection
        )


    forward_projections = np.asarray(
        forward_projections
    )


    geometry_feasible = bool(
        np.all(
            forward_projections
            >
            1e-8
        )
    )


    fully_feasible = bool(

        speed_feasible

        and

        geometry_feasible
    )


    # ========================================================
    # Diagnostics
    # ========================================================

    final_speed_change = float(
        delta_v[
            -1
        ]
    )


    final_position_shift = float(
        np.linalg.norm(

            modified_pos[
                -1
            ]

            -

            pos[
                -1
            ]
        )
    )


    max_position_shift = float(
        np.max(
            np.linalg.norm(
                modified_pos
                -
                pos,
                axis=1,
            )
        )
    )


    min_modified_speed = float(
        np.min(
            modified_speed
        )
    )


    min_forward_projection = float(
        np.min(
            forward_projections
        )
    )


    return {

        "original_position":
            pos,

        "modified_position":
            modified_pos,

        "original_velocity":
            vel,

        "modified_velocity":
            modified_vel,

        "original_speed":
            speed,

        "modified_speed":
            modified_speed,

        "directions":
            directions,

        "delta_v_profile":
            delta_v,

        "delta_s_profile":
            delta_s,

        "speed_feasible":
            speed_feasible,

        "geometry_feasible":
            geometry_feasible,

        "fully_feasible":
            fully_feasible,

        "final_speed_change_mps":
            final_speed_change,

        "final_position_shift_m":
            final_position_shift,

        "max_position_shift_m":
            max_position_shift,

        "min_modified_speed_mps":
            min_modified_speed,

        "min_forward_projection_m":
            min_forward_projection,
    }
