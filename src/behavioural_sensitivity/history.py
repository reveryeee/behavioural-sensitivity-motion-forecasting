"""Common target eligibility and observed-history evidence (Cells 6 and 9)."""
import numpy as np
import pandas as pd
from .geometry import OBS_LEN, FUTURE_LEN, relative_geometry, velocity_components, wrap_angle

TARGET_OBJECT_TYPE = 'vehicle'
EXPECTED_OBS_TIMESTEPS = set(range(OBS_LEN))
EXPECTED_FUTURE_TIMESTEPS = set(range(OBS_LEN, OBS_LEN + FUTURE_LEN))
EXPECTED_ALL_TIMESTEPS = EXPECTED_OBS_TIMESTEPS | EXPECTED_FUTURE_TIMESTEPS

def evaluate_target_eligibility(
    scene_df,
):

    scene_id = str(
        scene_df["scenario_id"].iloc[0]
    )

    # --------------------------------------------------------
    # A. Resolve unique focal track
    # --------------------------------------------------------

    focal_ids = (
        scene_df.loc[
            scene_df["object_category"] == 3,
            "track_id",
        ]
        .astype(str)
        .unique()
        .tolist()
    )

    if len(focal_ids) != 1:

        return {
            "scene_id":
                scene_id,

            "target_id":
                None,

            "target_eligible":
                False,

            "target_rejection_reason":
                "non_unique_focal_track",
        }


    target_id = str(
        focal_ids[0]
    )


    # --------------------------------------------------------
    # B. Target must be an ordinary vehicle
    # --------------------------------------------------------

    target_df = (
        scene_df[
            scene_df["track_id"].astype(str)
            ==
            target_id
        ]
        .sort_values("timestep")
        .copy()
    )

    if len(target_df) == 0:

        return {
            "scene_id":
                scene_id,

            "target_id":
                target_id,

            "target_eligible":
                False,

            "target_rejection_reason":
                "target_track_missing",
        }


    object_types = (
        target_df["object_type"]
        .astype(str)
        .unique()
        .tolist()
    )

    if (
        len(object_types) != 1
        or
        object_types[0] != TARGET_OBJECT_TYPE
    ):

        return {
            "scene_id":
                scene_id,

            "target_id":
                target_id,

            "target_eligible":
                False,

            "target_rejection_reason":
                "target_not_vehicle",
        }


    if target_id == "AV":

        return {
            "scene_id":
                scene_id,

            "target_id":
                target_id,

            "target_eligible":
                False,

            "target_rejection_reason":
                "target_is_AV",
        }


    # --------------------------------------------------------
    # C. Temporal completeness
    # --------------------------------------------------------

    all_timesteps = set(
        target_df["timestep"]
        .astype(int)
        .tolist()
    )

    if all_timesteps != EXPECTED_ALL_TIMESTEPS:

        return {
            "scene_id":
                scene_id,

            "target_id":
                target_id,

            "target_eligible":
                False,

            "target_rejection_reason":
                "incomplete_target_timeline",
        }


    observed_timesteps = set(
        target_df.loc[
            target_df["observed"] == True,
            "timestep",
        ]
        .astype(int)
        .tolist()
    )

    future_timesteps = set(
        target_df.loc[
            target_df["observed"] == False,
            "timestep",
        ]
        .astype(int)
        .tolist()
    )


    if observed_timesteps != EXPECTED_OBS_TIMESTEPS:

        return {
            "scene_id":
                scene_id,

            "target_id":
                target_id,

            "target_eligible":
                False,

            "target_rejection_reason":
                "incomplete_observed_history",
        }


    if future_timesteps != EXPECTED_FUTURE_TIMESTEPS:

        return {
            "scene_id":
                scene_id,

            "target_id":
                target_id,

            "target_eligible":
                False,

            "target_rejection_reason":
                "incomplete_future_ground_truth",
        }


    # --------------------------------------------------------
    # D. Numerical integrity
    #
    # Only objective data-integrity checks.
    # No behavioral threshold is introduced here.
    # --------------------------------------------------------

    required_numeric_columns = [
        "position_x",
        "position_y",
        "heading",
    ]

    numeric_values = (
        target_df[
            required_numeric_columns
        ]
        .to_numpy(
            dtype=float
        )
    )

    if not np.isfinite(
        numeric_values
    ).all():

        return {
            "scene_id":
                scene_id,

            "target_id":
                target_id,

            "target_eligible":
                False,

            "target_rejection_reason":
                "non_finite_target_state",
        }


    # --------------------------------------------------------
    # E. Approved target
    # --------------------------------------------------------

    return {
        "scene_id":
            scene_id,

        "target_id":
            target_id,

        "target_eligible":
            True,

        "target_rejection_reason":
            None,

        "observed_frames":
            OBS_LEN,

        "future_frames":
            FUTURE_LEN,

        "object_type":
            TARGET_OBJECT_TYPE,
    }

def build_agent_history_evidence(
    scene_df,
    target_id,
):

    target_id = str(
        target_id
    )

    # --------------------------------------------------------
    # A. Observed history only
    # --------------------------------------------------------

    history = (
        scene_df[
            scene_df["observed"] == True
        ]
        .copy()
    )

    history["track_id"] = (
        history["track_id"]
        .astype(str)
    )


    # --------------------------------------------------------
    # B. Target observed states
    # --------------------------------------------------------

    target_history = (
        history[
            history["track_id"]
            == target_id
        ]
        .sort_values("timestep")
        .copy()
    )

    assert len(
        target_history
    ) == OBS_LEN


    target_by_t = (
        target_history
        .set_index("timestep")
    )


    # --------------------------------------------------------
    # C. Construct pairwise temporal evidence
    # --------------------------------------------------------

    evidence_rows = []


    for _, agent_row in history.iterrows():

        agent_id = str(
            agent_row["track_id"]
        )

        if agent_id == target_id:
            continue


        t = int(
            agent_row["timestep"]
        )


        # Target and agent must coexist at timestep t.
        if t not in target_by_t.index:
            continue


        target_row = (
            target_by_t.loc[t]
        )


        # ----------------------------------------------------
        # Position evidence
        #
        # Δp = p_a - p_T
        # ----------------------------------------------------

        target_xy = np.array([
            target_row["position_x"],
            target_row["position_y"],
        ], dtype=float)

        agent_xy = np.array([
            agent_row["position_x"],
            agent_row["position_y"],
        ], dtype=float)


        geometry = relative_geometry(
            target_xy=target_xy,
            agent_xy=agent_xy,
            theta_target=float(
                target_row["heading"]
            ),
        )


        # ----------------------------------------------------
        # Velocity evidence
        #
        # Δv = v_a - v_T
        # ----------------------------------------------------

        target_v = np.array([
            target_row["velocity_x"],
            target_row["velocity_y"],
        ], dtype=float)

        agent_v = np.array([
            agent_row["velocity_x"],
            agent_row["velocity_y"],
        ], dtype=float)


        target_vel_components = (
            velocity_components(
                target_v,
                float(
                    target_row["heading"]
                ),
            )
        )

        agent_vel_components = (
            velocity_components(
                agent_v,
                float(
                    target_row["heading"]
                ),
            )
        )


        rel_v_parallel = float(
            agent_vel_components[
                "v_parallel"
            ]
            -
            target_vel_components[
                "v_parallel"
            ]
        )

        rel_v_perp = float(
            agent_vel_components[
                "v_perp"
            ]
            -
            target_vel_components[
                "v_perp"
            ]
        )


        # ----------------------------------------------------
        # Heading evidence
        #
        # Δθ = wrap(θ_a - θ_T)
        # ----------------------------------------------------

        heading_difference = float(
            wrap_angle(
                float(
                    agent_row["heading"]
                )
                -
                float(
                    target_row["heading"]
                )
            )
        )


        evidence_rows.append({

            "scene_id":
                str(
                    scene_df[
                        "scenario_id"
                    ].iloc[0]
                ),

            "target_id":
                target_id,

            "agent_id":
                agent_id,

            "timestep":
                t,

            "agent_object_type":
                str(
                    agent_row[
                        "object_type"
                    ]
                ),

            # Target-relative position
            "d_parallel":
                geometry[
                    "d_parallel"
                ],

            "d_perp":
                geometry[
                    "d_perp"
                ],

            "euclidean_distance":
                geometry[
                    "euclidean_distance"
                ],

            # Absolute speed
            "target_speed":
                target_vel_components[
                    "speed"
                ],

            "agent_speed":
                agent_vel_components[
                    "speed"
                ],

            # Target-frame velocities
            "target_v_parallel":
                target_vel_components[
                    "v_parallel"
                ],

            "target_v_perp":
                target_vel_components[
                    "v_perp"
                ],

            "agent_v_parallel":
                agent_vel_components[
                    "v_parallel"
                ],

            "agent_v_perp":
                agent_vel_components[
                    "v_perp"
                ],

            # Relative velocity
            "rel_v_parallel":
                rel_v_parallel,

            "rel_v_perp":
                rel_v_perp,

            # Relative orientation
            "heading_difference":
                heading_difference,

            "heading_difference_deg":
                float(
                    np.rad2deg(
                        heading_difference
                    )
                ),
        })


    evidence_df = pd.DataFrame(
        evidence_rows
    )


    if len(evidence_df) == 0:
        return evidence_df


    evidence_df = (
        evidence_df
        .sort_values(
            [
                "agent_id",
                "timestep",
            ]
        )
        .reset_index(drop=True)
    )


    return evidence_df

def summarize_agent_history(
    evidence_df,
):

    if len(evidence_df) == 0:

        return pd.DataFrame()


    summary = (
        evidence_df
        .groupby(
            "agent_id",
            as_index=False,
        )
        .agg(
            object_type=(
                "agent_object_type",
                "first",
            ),

            observed_frames=(
                "timestep",
                "nunique",
            ),

            first_observed_timestep=(
                "timestep",
                "min",
            ),

            last_observed_timestep=(
                "timestep",
                "max",
            ),

            current_d_parallel=(
                "d_parallel",
                "last",
            ),

            current_d_perp=(
                "d_perp",
                "last",
            ),

            current_distance=(
                "euclidean_distance",
                "last",
            ),

            current_agent_speed=(
                "agent_speed",
                "last",
            ),

            current_rel_v_parallel=(
                "rel_v_parallel",
                "last",
            ),

            current_rel_v_perp=(
                "rel_v_perp",
                "last",
            ),

            current_heading_difference_deg=(
                "heading_difference_deg",
                "last",
            ),
        )
    )


    return summary
