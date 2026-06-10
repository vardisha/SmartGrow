import streamlit as st
import pandas as pd
from utils.auth import logout_button


def dashboard_page():
    st.markdown(
        """
        <style>
            .block-container {
                padding-top: 1.5rem;
            }

            .app-title {
                font-size: 72px;
                font-weight: 800;
                color: #1f2937;
                margin-bottom: 0px;
            }

            .welcome-text {
                font-size: 18px;
                color: #1f2937;
                margin-top: 0px;
                margin-bottom: 32px;
            }

            .section-title {
                font-size: 32px;
                font-weight: 700;
                color: #1f2937;
                margin-bottom: 20px;
            }

            .small-button button {
                height: 48px !important;
                min-height: 48px !important;
                padding: 0px 20px !important;
                border-radius: 14px !important;
                border: 1px solid #d1d5db !important;
                background-color: white !important;
                color: #111827 !important;
                font-size: 16px !important;
                font-weight: 500 !important;
                box-shadow: 0 1px 4px rgba(0,0,0,0.06);
            }

            div[class*="st-key-structure_card_"] button {
                width: 100% !important;
                height: 280px !important;
                min-height: 280px !important;
                border-radius: 18px !important;
                border: 1px solid #d1d5db !important;
                color: #111827 !important;
                font-family: inherit !important;
                font-size: 22px !important;
                line-height: 2 !important;
                text-align: center !important;
                white-space: pre-line !important;
                padding: 18px !important;
                box-shadow: 0 2px 6px rgba(0,0,0,0.06) !important;
            }

            div[class*="st-key-structure_card_pre_planting_"] button {
                background-color: #fef3c7 !important;
            }

            div[class*="st-key-structure_card_post_planting_"] button {
                background-color: #dcfce7 !important;
            }

            div[class*="st-key-structure_card_end_of_cycle_"] button {
                background-color: #dbeafe !important;
            }

            div[class*="st-key-structure_card_pre_planting_"] button:hover {
                background-color: #fde68a !important;
                border-color: #f59e0b !important;
            }

            div[class*="st-key-structure_card_post_planting_"] button:hover {
                background-color: #bbf7d0 !important;
                border-color: #22c55e !important;
            }

            div[class*="st-key-structure_card_end_of_cycle_"] button:hover {
                background-color: #bfdbfe !important;
                border-color: #3b82f6 !important;
            }


            @keyframes restrictedTextBlink {
                0% {
                    opacity: 1;
                }
                50% {
                    opacity: 0.25;
                }
                100% {
                    opacity: 1;
                }
            }

            @keyframes alertPulse {
                0% {
                    opacity: 0.25;
                    transform: scale(1);
                }
                50% {
                    opacity: 1;
                    transform: scale(1.035);
                }
                100% {
                    opacity: 0.25;
                    transform: scale(1);
                }
            }

            div[class*="_alert"] button {
                border: 3px solid #ef4444 !important;
                position: relative !important;
                overflow: visible !important;
            }

            div[class*="_alert"] button::after {
                content: "" !important;
                position: absolute !important;
                inset: -6px !important;
                border: 4px solid #ef4444 !important;
                border-radius: 22px !important;
                pointer-events: none !important;
                animation: alertPulse 1s infinite ease-in-out !important;
            }

            .restricted-entry-space {
                height: 42px !important;
                display: flex !important;
                align-items: flex-end !important;
                justify-content: center !important;
                margin-bottom: 12px !important;
                overflow: visible !important;
            }

            .restricted-entry-label {
                display: inline-flex !important;
                align-items: center !important;
                justify-content: center !important;
                gap: 6px !important;
                padding: 5px 12px !important;
                border-radius: 999px !important;
                background-color: #fee2e2 !important;
                border: 1px solid #fca5a5 !important;
                color: #dc2626 !important;
                font-weight: 700 !important;
                font-size: 14px !important;
                white-space: nowrap !important;
                animation: restrictedTextBlink 1.2s infinite !important;
            }           
        </style>
        """,
        unsafe_allow_html=True
    )

    if "selected_structure" not in st.session_state:
        st.session_state.selected_structure = None

    file_path = f"data/{st.session_state.farmer_id}.xlsx"

    try:
        structures_df = pd.read_excel(file_path, sheet_name="Structures")
        plots_df = pd.read_excel(file_path, sheet_name="Plots")
        structure_status_df = pd.read_excel(file_path, sheet_name="StructureStatus")
        growing_status_df = pd.read_excel(file_path, sheet_name="PlotGrowingStatus")

        action_definitions_df = pd.read_excel(file_path, sheet_name="ActionDefinitions")
        structure_checklist_df = pd.read_excel(file_path, sheet_name="StructureChecklistActions")
        plot_checklist_df = pd.read_excel(file_path, sheet_name="PlotChecklistActions")
        plot_recurring_df = pd.read_excel(file_path, sheet_name="PlotRecurringActions")

    except FileNotFoundError:
        st.error("No Excel file found for this farmer. Please register and upload a file first.")
        logout_button()
        return

    except ValueError:
        st.error(
            "The Excel file must include sheets: Structures, Plots, StructureStatus, "
            "PlotGrowingStatus, ActionDefinitions, StructureChecklistActions, "
            "PlotChecklistActions, PlotRecurringActions."
        )
        logout_button()
        return
    farmer_id = st.session_state.farmer_id
    structures_df = structures_df[
        structures_df["FarmerID"].astype(str) == str(farmer_id)
    ]

    farmer_name = farmer_id
    if "FarmerName" in structures_df.columns and not structures_df.empty:
        farmer_name = structures_df.iloc[0]["FarmerName"]

    # ---------- Main Structures Page ----------
    if st.session_state.selected_structure is None:
        _, logout_col = st.columns([10, 1])

        with logout_col:
            st.markdown('<div class="small-button">', unsafe_allow_html=True)

            if st.button("Logout", key="top_logout"):
                st.session_state.is_logged_in = False
                st.session_state.farmer_id = ""
                st.session_state.current_page = "welcome"
                st.rerun()

            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="app-title">SmartGrow 🌱</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="welcome-text">Welcome, {farmer_name}</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Structures Overview</div>', unsafe_allow_html=True)

        today = pd.Timestamp.today().normalize()

        total_structures = structures_df["StructureID"].nunique()

        # ---------- Active Alerts ----------
        active_alerts = 0
        alert_structures = set()

        for _, action in plot_recurring_df.iterrows():
            action_id = action["ActionID"]

            action_definition = action_definitions_df[
                action_definitions_df["ActionID"] == action_id
            ]

            if action_definition.empty:
                continue

            frequency_days = action_definition.iloc[0]["FrequencyDays"]
            last_done_date = action["LastDoneDate"]

            if pd.notna(frequency_days) and pd.notna(last_done_date):
                frequency_days = int(frequency_days)

                next_due_date = (
                    pd.to_datetime(last_done_date).normalize()
                    + pd.Timedelta(days=frequency_days)
                )

                if next_due_date < today:
                    active_alerts += 1
                    alert_structures.add(action["StructureID"])


        # ---------- Restricted Entry ----------
        restricted_structures = set()

        # Recurring actions with entry waiting time
        for _, action in plot_recurring_df.iterrows():
            action_id = action["ActionID"]

            action_definition = action_definitions_df[
                action_definitions_df["ActionID"] == action_id
            ]

            if action_definition.empty:
                continue

            waiting_days = action_definition.iloc[0]["EntryWaitingDays"]
            last_done_date = action["LastDoneDate"]

            if pd.notna(waiting_days) and pd.notna(last_done_date):
                waiting_days = int(waiting_days)

                restricted_until = (
                    pd.to_datetime(last_done_date).normalize()
                    + pd.Timedelta(days=waiting_days)
                )

                if restricted_until >= today:
                    restricted_structures.add(action["StructureID"])


        # Plot checklist actions with entry waiting time
        for _, action in plot_checklist_df.iterrows():
            action_id = action["ActionID"]

            action_definition = action_definitions_df[
                action_definitions_df["ActionID"] == action_id
            ]

            if action_definition.empty:
                continue

            waiting_days = action_definition.iloc[0]["EntryWaitingDays"]
            done_date = action["DoneDate"]
            is_done = str(action["IsDone"]).lower() in ["yes", "true", "1"]

            if is_done and pd.notna(waiting_days) and pd.notna(done_date):
                waiting_days = int(waiting_days)

                restricted_until = (
                    pd.to_datetime(done_date).normalize()
                    + pd.Timedelta(days=waiting_days)
                )

                if restricted_until >= today:
                    restricted_structures.add(action["StructureID"])


        # Structure checklist actions with entry waiting time
        for _, action in structure_checklist_df.iterrows():
            action_id = action["ActionID"]

            action_definition = action_definitions_df[
                action_definitions_df["ActionID"] == action_id
            ]

            if action_definition.empty:
                continue

            waiting_days = action_definition.iloc[0]["EntryWaitingDays"]
            done_date = action["DoneDate"]
            is_done = str(action["IsDone"]).lower() in ["yes", "true", "1"]

            if is_done and pd.notna(waiting_days) and pd.notna(done_date):
                waiting_days = int(waiting_days)

                restricted_until = (
                    pd.to_datetime(done_date).normalize()
                    + pd.Timedelta(days=waiting_days)
                )

                if restricted_until >= today:
                    restricted_structures.add(action["StructureID"])


        restricted_entry_count = len(restricted_structures)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("🏠 Structures", total_structures)

        with col2:
            st.metric("🚨 Active Alerts", active_alerts)

        with col3:
            st.metric("⛔ Restricted Entry", restricted_entry_count)

        legend_col1, legend_col2, legend_col3 = st.columns(3)

        with legend_col1:
            st.markdown("🟨 **Pre-Planting**")

        with legend_col2:
            st.markdown("🟩 **Post-Planting**")

        with legend_col3:
            st.markdown("🟦 **End of Cycle**")

        st.write("Select a structure to view its details.")

        cols_per_row = 4

        for i in range(0, len(structures_df), cols_per_row):
            cols = st.columns(cols_per_row, gap="large")

            for j, (_, structure) in enumerate(
                structures_df.iloc[i:i + cols_per_row].iterrows()
            ):
                structure_id = structure["StructureID"]
                structure_name = structure["StructureName"]
                structure_type = structure["StructureType"]
                has_active_alerts = structure_id in alert_structures
                has_restricted_entry = structure_id in restricted_structures

                structure_plots = plots_df[
                    plots_df["StructureID"] == structure_id
                ]

                plots_count = structure_plots["PlotID"].nunique()

                status_row = structure_status_df[
                    structure_status_df["StructureID"] == structure_id
                ]

                if not status_row.empty:
                    classification = status_row.iloc[0]["Classification"]
                else:
                    classification = "Unknown"

                if classification == "Pre-Planting":
                    card_color = "#fef3c7"

                elif classification == "Post-Planting":
                    card_color = "#dcfce7"

                elif classification == "End of Cycle":
                    card_color = "#dbeafe"

                else:
                    card_color = "#f9fafb"

                restricted_text = ""

                if has_restricted_entry:
                    restricted_until_dates = []

                    structure_recurring_actions = plot_recurring_df[
                        plot_recurring_df["StructureID"] == structure_id
                    ]

                    for _, restricted_action in structure_recurring_actions.iterrows():
                        action_definition = action_definitions_df[
                            action_definitions_df["ActionID"] == restricted_action["ActionID"]
                        ]

                        if action_definition.empty:
                            continue

                        waiting_days = action_definition.iloc[0]["EntryWaitingDays"]
                        last_done_date = restricted_action["LastDoneDate"]

                        if pd.notna(waiting_days) and pd.notna(last_done_date):
                            restricted_until = (
                                pd.to_datetime(last_done_date).normalize()
                                + pd.Timedelta(days=int(waiting_days))
                            )

                            if restricted_until >= today:
                                restricted_until_dates.append(restricted_until)

                    structure_plot_checklist_actions = plot_checklist_df[
                        plot_checklist_df["StructureID"] == structure_id
                    ]

                    for _, restricted_action in structure_plot_checklist_actions.iterrows():
                        action_definition = action_definitions_df[
                            action_definitions_df["ActionID"] == restricted_action["ActionID"]
                        ]

                        if action_definition.empty:
                            continue

                        waiting_days = action_definition.iloc[0]["EntryWaitingDays"]
                        done_date = restricted_action["DoneDate"]
                        is_done = str(restricted_action["IsDone"]).lower() in ["yes", "true", "1"]

                        if is_done and pd.notna(waiting_days) and pd.notna(done_date):
                            restricted_until = (
                                pd.to_datetime(done_date).normalize()
                                + pd.Timedelta(days=int(waiting_days))
                            )

                            if restricted_until >= today:
                                restricted_until_dates.append(restricted_until)

                    structure_checklist_actions = structure_checklist_df[
                        structure_checklist_df["StructureID"] == structure_id
                    ]

                    for _, restricted_action in structure_checklist_actions.iterrows():
                        action_definition = action_definitions_df[
                            action_definitions_df["ActionID"] == restricted_action["ActionID"]
                        ]

                        if action_definition.empty:
                            continue

                        waiting_days = action_definition.iloc[0]["EntryWaitingDays"]
                        done_date = restricted_action["DoneDate"]
                        is_done = str(restricted_action["IsDone"]).lower() in ["yes", "true", "1"]

                        if is_done and pd.notna(waiting_days) and pd.notna(done_date):
                            restricted_until = (
                                pd.to_datetime(done_date).normalize()
                                + pd.Timedelta(days=int(waiting_days))
                            )

                            if restricted_until >= today:
                                restricted_until_dates.append(restricted_until)

                    if restricted_until_dates:
                        restricted_until_display = max(restricted_until_dates).strftime("%d/%m/%Y")
                    else:
                        restricted_until_display = ""

                card_text = f"""{structure_name} (ID: {structure_id})

Type: {structure_type}

Status: {classification}

{plots_count} plots{restricted_text}"""

                with cols[j]:
                    status_key = (
                        classification
                        .lower()
                        .replace(" ", "_")
                        .replace("-", "_")
                    )

                    if has_active_alerts:
                        status_key += "_alert"
                    if has_restricted_entry:
                        restricted_html = f"""
                        <div class="restricted-entry-space">
                            <div class="restricted-entry-label">
                                ⛔ Restricted Entry Until {restricted_until_display}
                            </div>
                        </div>
                        """
                    else:
                        restricted_html = """
                        <div class="restricted-entry-space"></div>
                        """

                    st.markdown(restricted_html, unsafe_allow_html=True)

                    if st.button(
                        card_text,
                        key=f"structure_card_{status_key}_{structure_id}",
                        width="stretch"
                    ):
                        st.session_state.selected_structure = structure_id
                        st.rerun()

    # ---------- Specific Structure Drill Down ----------
    else:
        selected_structure_id = st.session_state.selected_structure

        selected_structure = structures_df[
            structures_df["StructureID"] == selected_structure_id
        ].iloc[0]

        selected_status = structure_status_df[
            structure_status_df["StructureID"] == selected_structure_id
        ]

        if not selected_status.empty:
            selected_classification = selected_status.iloc[0]["Classification"]
        else:
            selected_classification = "Unknown"

        structure_plots = plots_df[
            plots_df["StructureID"] == selected_structure_id
        ]

        top_left, middle_space, top_right = st.columns([1, 10, 1])
        with top_left:
            if st.button("⬅ Back to Structures"):
               st.session_state.selected_structure = None
               st.rerun()

        with top_right:
            
            if st.button("Logout", key="details_logout"):
                st.session_state.is_logged_in = False
                st.session_state.farmer_id = ""
                st.session_state.current_page = "welcome"
                st.rerun()
            st.markdown('</div>', unsafe_allow_html=True)
            

        st.subheader(f"{selected_structure['StructureName']} Details")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Structure ID", selected_structure["StructureID"])

        with col2:
            st.metric("Structure Type", selected_structure["StructureType"])

        with col3:
            st.metric("Classification", selected_classification)

        with col4:
            st.metric("Plots", structure_plots["PlotID"].nunique())


        if selected_classification in ["Pre-Planting", "End of Cycle"]:

            st.subheader("Structure Checklist Actions")

            structure_actions = structure_checklist_df[
                structure_checklist_df["StructureID"] == selected_structure_id
            ]

            structure_actions = structure_actions.merge(
                action_definitions_df,
                on="ActionID",
                how="left"
            )

            structure_actions = structure_actions[
                structure_actions["Classification"] == selected_classification
            ]
            if structure_actions.empty:
                st.info("No checklist actions found for this structure.")

            else:
                for domain in structure_actions["Domain"].dropna().unique():

                    domain_actions = structure_actions[
                        structure_actions["Domain"] == domain
                    ]

                    completed_count = (
                        domain_actions["IsDone"]
                        .astype(str)
                        .str.lower()
                        .isin(["yes", "true", "1"])
                        .sum()
                    )

                    total_count = len(domain_actions)

                    with st.container(border=True):

                        col1, col2 = st.columns([5, 1])

                        with col1:
                            st.markdown(f"### {domain}")

                        with col2:
                            st.markdown(
                                f"""
                                <div style="
                                    text-align:right;
                                    font-size:18px;
                                    font-weight:600;
                                    color:#2e7d32;
                                    padding-top:10px;
                                ">
                                    {completed_count}/{total_count} completed
                                </div>
                                """,
                                unsafe_allow_html=True
                            )

                        st.markdown("---")

                        for _, action in domain_actions.iterrows():

                            action_name = action["ActionName"]

                            is_done = str(action["IsDone"]).lower() in [
                                "yes", "true", "1"
                            ]

                            done_date = action["DoneDate"]

                            if pd.notna(done_date):
                                done_date = pd.to_datetime(done_date).strftime("%d/%m/%Y")
                            else:
                                done_date = ""

                            icon = "✓" if is_done else "○"

                            status_text = "Done" if is_done else "Not Completed"

                            status_color = "#2e7d32" if is_done else "#9ca3af"

                            col1, col2, col3, col4 = st.columns([5, 2, 2, 2])

                            with col1:
                                st.markdown(
                                    f"""
                                    <div style="
                                        font-size:17px;
                                        padding:8px 0px;
                                    ">
                                        {icon} {action_name}
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                            with col2:
                                st.markdown(
                                    f"""
                                    <div style="
                                        color:{status_color};
                                        font-weight:600;
                                        font-size:16px;
                                        padding:8px 0px;
                                    ">
                                        {status_text}
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                            with col3:
                                if is_done:
                                    st.markdown(
                                        f"""
                                        <div style="
                                            color:#6b7280;
                                            font-size:15px;
                                            padding:8px 0px;
                                        ">
                                            {done_date}
                                        </div>
                                        """,
                                        unsafe_allow_html=True
                                    )
                                else:
                                    selected_done_date = st.date_input(
                                        "Done date",
                                        value=pd.Timestamp.today().date(),
                                        key=f"structure_checklist_date_{selected_structure_id}_{action['ActionID']}"
                                    )

                            with col4:

                                if not is_done:

                                    action_id = action["ActionID"]
                            
                                    if st.button(
                                        "Mark as Done",
                                        key=f"done_{selected_structure_id}_{action_id}"
                                    ):

                                        structure_checklist_df.loc[
                                            (structure_checklist_df["StructureID"] == selected_structure_id) &
                                            (structure_checklist_df["ActionID"] == action_id),
                                            "IsDone"
                                        ] = "Yes"

                                        structure_checklist_df.loc[
                                            (structure_checklist_df["StructureID"] == selected_structure_id) &
                                            (structure_checklist_df["ActionID"] == action_id),
                                            "DoneDate"
                                        ] = pd.to_datetime(selected_done_date)
                                        with pd.ExcelWriter(
                                            file_path,
                                            engine="openpyxl",
                                            mode="a",
                                            if_sheet_exists="replace"
                                        ) as writer:

                                            structures_df.to_excel(
                                                writer,
                                                sheet_name="Structures",
                                                index=False
                                            )

                                            plots_df.to_excel(
                                                writer,
                                                sheet_name="Plots",
                                                index=False
                                            )

                                            structure_status_df.to_excel(
                                                writer,
                                                sheet_name="StructureStatus",
                                                index=False
                                            )

                                            structure_checklist_df.to_excel(
                                                writer,
                                                sheet_name="StructureChecklistActions",
                                                index=False
                                            )

                                            growing_status_df.to_excel(
                                                writer,
                                                sheet_name="PlotGrowingStatus",
                                                index=False
                                            )

                                            plot_recurring_df.to_excel(
                                                writer,
                                                sheet_name="PlotRecurringActions",
                                                index=False
                                            )

                                        st.rerun()

                                else:
                                    st.success("Completed")
            # ---------- Planting Setup Form ----------
            if selected_classification == "Pre-Planting":

                all_pre_planting_done = (
                    not structure_actions.empty and
                    structure_actions["IsDone"]
                    .astype(str)
                    .str.lower()
                    .isin(["yes", "true", "1"])
                    .all()
                )

                selected_structure_has_restricted_entry = False

                for _, restricted_action in structure_actions.iterrows():
                    waiting_days = restricted_action["EntryWaitingDays"]
                    done_date = restricted_action["DoneDate"]
                    is_done_waiting = str(restricted_action["IsDone"]).lower() in ["yes", "true", "1"]

                    if is_done_waiting and pd.notna(waiting_days) and pd.notna(done_date):
                        restricted_until = (
                            pd.to_datetime(done_date).normalize()
                            + pd.Timedelta(days=int(waiting_days))
                        )

                        if restricted_until >= pd.Timestamp.today().normalize():
                            selected_structure_has_restricted_entry = True
                            break

                if all_pre_planting_done and not selected_structure_has_restricted_entry:

                    st.markdown("---")
                    st.subheader("🌱 Planting Setup Form")

                    st.markdown(
                        """
                        <div style="direction:ltr; text-align:left;">
                        """,
                        unsafe_allow_html=True
                    )

                    st.info(
                        "This structure is ready for planting. Fill in the planting details for each plot."
                    )

                    for _, plot in structure_plots.iterrows():

                        plot_id = plot["PlotID"]

                        with st.container(border=True):

                            col1, col2, col3, col4 = st.columns([1, 2, 2, 2])

                            with col1:
                                st.markdown("##### Plot ID")
                                st.markdown(
                                    f"""
                                    <div style="
                                        padding-top:12px;
                                        font-size:18px;
                                        font-weight:600;
                                        color:#374151;
                                    ">
                                        {plot_id}
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                            with col2:
                                st.markdown("##### התאמת תוכנית השקייה ודישון")

                                irrigation_adjusted = st.checkbox(
                                    "",
                                    key=f"planting_irrigation_{selected_structure_id}_{plot_id}"
                                )

                            with col3:
                                variety_name = st.text_input(
                                    "Variety",
                                    key=f"planting_variety_{selected_structure_id}_{plot_id}"
                                )

                            with col4:
                                planting_date = st.date_input(
                                    "Planting Date",
                                    value=pd.Timestamp.today().date(),
                                    key=f"planting_date_{selected_structure_id}_{plot_id}"
                                )

                    if st.button("Start Planting Cycle", key=f"start_planting_{selected_structure_id}"):

                        post_plot_actions = action_definitions_df[
                            (action_definitions_df["Classification"] == "Post-Planting") &
                            (action_definitions_df["TargetLevel"] == "Plot")
                        ]

                        planting_action_id = action_definitions_df[
                            action_definitions_df["ActionName"].astype(str).str.contains("שתילה", na=False)
                        ].iloc[0]["ActionID"]

                        irrigation_action_id = action_definitions_df[
                            action_definitions_df["ActionName"].astype(str).str.contains("השקייה|דישון", na=False)
                        ].iloc[0]["ActionID"]

                        for _, plot in structure_plots.iterrows():
                            plot_id = plot["PlotID"]

                            variety_name = st.session_state[f"planting_variety_{selected_structure_id}_{plot_id}"]
                            planting_date = pd.to_datetime(
                                st.session_state[f"planting_date_{selected_structure_id}_{plot_id}"]
                            )
                            irrigation_adjusted = st.session_state[f"planting_irrigation_{selected_structure_id}_{plot_id}"]

                            # ---------- PlotGrowingStatus ----------
                            existing_growing_row = (
                                (growing_status_df["StructureID"] == selected_structure_id) &
                                (growing_status_df["PlotID"] == plot_id)
                            )

                            if existing_growing_row.any():
                                growing_status_df.loc[
                                    existing_growing_row,
                                    ["VarietyName", "PlantingDate"]
                                ] = [variety_name, planting_date]
                            else:
                                growing_status_df = pd.concat(
                                    [
                                        growing_status_df,
                                        pd.DataFrame([{
                                            "PlotID": plot_id,
                                            "StructureID": selected_structure_id,
                                            "VarietyName": variety_name,
                                            "PlantingDate": planting_date
                                        }])
                                    ],
                                    ignore_index=True
                                )

                            # ---------- Create missing Post-Planting actions ----------
                            for _, action_def in post_plot_actions.iterrows():
                                action_id = action_def["ActionID"]
                                action_type = action_def["ActionType"]

                                if action_type == "Checklist":
                                    existing_action_row = (
                                        (plot_checklist_df["StructureID"] == selected_structure_id) &
                                        (plot_checklist_df["PlotID"] == plot_id) &
                                        (plot_checklist_df["ActionID"] == action_id)
                                    )

                                    if not existing_action_row.any():
                                        plot_checklist_df = pd.concat(
                                            [
                                                plot_checklist_df,
                                                pd.DataFrame([{
                                                    "PlotID": plot_id,
                                                    "StructureID": selected_structure_id,
                                                    "ActionID": action_id,
                                                    "IsDone": "No",
                                                    "DoneDate": pd.NaT
                                                }])
                                            ],
                                            ignore_index=True
                                        )

                                elif action_type == "Recurring":
                                    existing_action_row = (
                                        (plot_recurring_df["StructureID"] == selected_structure_id) &
                                        (plot_recurring_df["PlotID"] == plot_id) &
                                        (plot_recurring_df["ActionID"] == action_id)
                                    )

                                    if not existing_action_row.any():
                                        plot_recurring_df = pd.concat(
                                            [
                                                plot_recurring_df,
                                                pd.DataFrame([{
                                                    "PlotID": plot_id,
                                                    "StructureID": selected_structure_id,
                                                    "ActionID": action_id,
                                                    "LastDoneDate": planting_date
                                                }])
                                            ],
                                            ignore_index=True
                                        )

                            # ---------- Mark planting as done ----------
                            plot_checklist_df.loc[
                                (plot_checklist_df["StructureID"] == selected_structure_id) &
                                (plot_checklist_df["PlotID"] == plot_id) &
                                (plot_checklist_df["ActionID"] == planting_action_id),
                                ["IsDone", "DoneDate"]
                            ] = ["Yes", planting_date]

                            # ---------- Mark irrigation plan as done only if checked ----------
                            if irrigation_adjusted:
                                plot_checklist_df.loc[
                                    (plot_checklist_df["StructureID"] == selected_structure_id) &
                                    (plot_checklist_df["PlotID"] == plot_id) &
                                    (plot_checklist_df["ActionID"] == irrigation_action_id),
                                    ["IsDone", "DoneDate"]
                                ] = ["Yes", planting_date]

                        # ---------- Update StructureStatus ----------
                        structure_status_df.loc[
                            structure_status_df["StructureID"] == selected_structure_id,
                            "Classification"
                        ] = "Post-Planting"
                        pre_planting_action_ids = action_definitions_df[
                            action_definitions_df["Classification"] == "Pre-Planting"
                        ]["ActionID"].tolist()
                        structure_checklist_df = structure_checklist_df[
                            ~(
                                (structure_checklist_df["StructureID"] == selected_structure_id) &
                                (structure_checklist_df["ActionID"].isin(pre_planting_action_ids))
                            )
                        ]
                    

                        # ---------- Save Excel ----------
                        with pd.ExcelWriter(
                            file_path,
                            engine="openpyxl",
                            mode="a",
                            if_sheet_exists="replace"
                        ) as writer:
                            structures_df.to_excel(writer, sheet_name="Structures", index=False)
                            plots_df.to_excel(writer, sheet_name="Plots", index=False)
                            structure_status_df.to_excel(writer, sheet_name="StructureStatus", index=False)
                            growing_status_df.to_excel(writer, sheet_name="PlotGrowingStatus", index=False)
                            action_definitions_df.to_excel(writer, sheet_name="ActionDefinitions", index=False)
                            structure_checklist_df.to_excel(writer, sheet_name="StructureChecklistActions", index=False)
                            plot_checklist_df.to_excel(writer, sheet_name="PlotChecklistActions", index=False)
                            plot_recurring_df.to_excel(writer, sheet_name="PlotRecurringActions", index=False)

                        st.session_state.selected_structure = None
                        st.rerun()

            # ---------- End of Cycle → Pre-Planting ----------
            if selected_classification == "End of Cycle":

                all_end_cycle_done = (
                    not structure_actions.empty and
                    structure_actions["IsDone"]
                    .astype(str)
                    .str.lower()
                    .isin(["yes", "true", "1"])
                    .all()
                )

                selected_structure_has_restricted_entry = False

                for _, restricted_action in structure_actions.iterrows():
                    waiting_days = restricted_action["EntryWaitingDays"]
                    done_date = restricted_action["DoneDate"]
                    is_done_waiting = str(restricted_action["IsDone"]).lower() in ["yes", "true", "1"]

                    if is_done_waiting and pd.notna(waiting_days) and pd.notna(done_date):
                        restricted_until = (
                            pd.to_datetime(done_date).normalize()
                            + pd.Timedelta(days=int(waiting_days))
                        )

                        if restricted_until >= pd.Timestamp.today().normalize():
                            selected_structure_has_restricted_entry = True
                            break

                if all_end_cycle_done and not selected_structure_has_restricted_entry:

                    st.markdown("---")
                    st.subheader("🌱 Ready for a New Planting Cycle")

                    st.success(
                        "All end-of-cycle tasks were completed, and the structure is ready to begin a new pre-planting cycle."
                    )

                    if st.button(
                        "Start New Pre-Planting Cycle",
                        key=f"move_to_pre_planting_{selected_structure_id}"
                    ):

                        structure_status_df.loc[
                            structure_status_df["StructureID"] == selected_structure_id,
                            "Classification"
                        ] = "Pre-Planting"

                        end_cycle_action_ids = action_definitions_df[
                            action_definitions_df["Classification"] == "End of Cycle"
                        ]["ActionID"].tolist()

                        structure_checklist_df = structure_checklist_df[
                            ~(
                                (structure_checklist_df["StructureID"] == selected_structure_id) &
                                (structure_checklist_df["ActionID"].isin(end_cycle_action_ids))
                            )
                        ]

                        pre_planting_actions = action_definitions_df[
                            (action_definitions_df["Classification"] == "Pre-Planting") &
                            (action_definitions_df["TargetLevel"] == "Structure")
                        ]

                        for _, action_def in pre_planting_actions.iterrows():
                            action_id = action_def["ActionID"]

                            existing_action = (
                                (structure_checklist_df["StructureID"] == selected_structure_id) &
                                (structure_checklist_df["ActionID"] == action_id)
                            )

                            if not existing_action.any():
                                structure_checklist_df = pd.concat(
                                    [
                                        structure_checklist_df,
                                        pd.DataFrame([{
                                            "StructureID": selected_structure_id,
                                            "ActionID": action_id,
                                            "IsDone": "No",
                                            "DoneDate": pd.NaT
                                        }])
                                    ],
                                    ignore_index=True
                                )

                        with pd.ExcelWriter(
                            file_path,
                            engine="openpyxl",
                            mode="a",
                            if_sheet_exists="replace"
                        ) as writer:
                            structures_df.to_excel(writer, sheet_name="Structures", index=False)
                            plots_df.to_excel(writer, sheet_name="Plots", index=False)
                            structure_status_df.to_excel(writer, sheet_name="StructureStatus", index=False)
                            growing_status_df.to_excel(writer, sheet_name="PlotGrowingStatus", index=False)
                            action_definitions_df.to_excel(writer, sheet_name="ActionDefinitions", index=False)
                            structure_checklist_df.to_excel(writer, sheet_name="StructureChecklistActions", index=False)
                            plot_checklist_df.to_excel(writer, sheet_name="PlotChecklistActions", index=False)
                            plot_recurring_df.to_excel(writer, sheet_name="PlotRecurringActions", index=False)

                        st.session_state.selected_structure = None
                        st.rerun()


        elif selected_classification == "Post-Planting":

            st.subheader("Plots in this Structure")

            if structure_plots.empty:
                st.info("No plots found for this structure.")

            else:
                today = pd.Timestamp.today().normalize()

                for _, plot in structure_plots.iterrows():

                    plot_id = plot["PlotID"]

                    plot_status = growing_status_df[
                        (growing_status_df["StructureID"] == selected_structure_id) &
                        (growing_status_df["PlotID"] == plot_id)
                    ]

                    if not plot_status.empty:
                        variety_name = plot_status.iloc[0]["VarietyName"]
                        planting_date = plot_status.iloc[0]["PlantingDate"]
                    else:
                        variety_name = "Unknown"
                        planting_date = ""

                    if pd.notna(planting_date) and planting_date != "":
                        planting_date = pd.to_datetime(planting_date).strftime("%d/%m/%Y")

                    plot_checklist_actions = plot_checklist_df[
                        (plot_checklist_df["StructureID"] == selected_structure_id) &
                        (plot_checklist_df["PlotID"] == plot_id)
                    ].merge(
                        action_definitions_df,
                        on="ActionID",
                        how="left"
                    )

                    plot_checklist_actions = plot_checklist_actions[
                        (plot_checklist_actions["Classification"] == selected_classification) &
                        (plot_checklist_actions["ActionType"] == "Checklist") &
                        (plot_checklist_actions["TargetLevel"] == "Plot")
                    ]

                    plot_recurring_actions = plot_recurring_df[
                        (plot_recurring_df["StructureID"] == selected_structure_id) &
                        (plot_recurring_df["PlotID"] == plot_id)
                    ].merge(
                        action_definitions_df,
                        on="ActionID",
                        how="left"
                    )

                    plot_recurring_actions = plot_recurring_actions[
                        (plot_recurring_actions["Classification"] == selected_classification) &
                        (plot_recurring_actions["ActionType"] == "Recurring") &
                        (plot_recurring_actions["TargetLevel"] == "Plot")
                    ]

                    with st.container(border=True):

                        crop_age_text = ""

                        if pd.notna(planting_date) and planting_date != "":
                            planting_date_timestamp = pd.to_datetime(planting_date, dayfirst=True).normalize()
                            crop_age = (today - planting_date_timestamp).days
                            crop_age_text = f"{crop_age} days"

                        overdue_count = 0

                        if not plot_recurring_actions.empty:
                            for _, action_check in plot_recurring_actions.iterrows():
                                frequency_days_check = action_check["FrequencyDays"]
                                last_done_check = action_check["LastDoneDate"]

                                if pd.notna(frequency_days_check) and pd.notna(last_done_check):
                                    frequency_days_check = int(frequency_days_check)
                                    last_done_timestamp_check = pd.to_datetime(last_done_check).normalize()
                                    next_due_timestamp_check = last_done_timestamp_check + pd.Timedelta(days=frequency_days_check)

                                    if (next_due_timestamp_check - today).days < 0:
                                        overdue_count += 1

                        st.markdown(f"## Plot {plot_id}")

                        info_col1, info_col2, info_col3 = st.columns(3)

                        with info_col1:
                            st.markdown(f"**Variety:** {variety_name}")

                        with info_col2:
                            st.markdown(f"**Planting Date:** {planting_date}")

                        with info_col3:
                            st.markdown(f"**Crop Age:** {crop_age_text}")

                        if overdue_count > 0:
                            st.markdown(
                                f"""
                                <div style="
                                    background-color:#fee2e2;
                                    border:1px solid #ef4444;
                                    color:#111827;
                                    padding:14px;
                                    border-radius:10px;
                                    font-weight:600;
                                    margin-bottom:15px;
                                ">
                                    ⚠ {overdue_count} overdue tasks
                                </div>
                                """,
                                unsafe_allow_html=True
                            )

                        st.markdown("---")

                        # ---------- Plot Checklist Actions ----------
                        if not plot_checklist_actions.empty:
                            st.markdown("### Plot Checklist Actions")

                            for domain in plot_checklist_actions["Domain"].dropna().unique():

                                st.markdown(f"#### {domain}")

                                domain_actions = plot_checklist_actions[
                                    plot_checklist_actions["Domain"] == domain
                                ]

                                checklist_cols = st.columns(4)

                                for index, (_, action) in enumerate(domain_actions.iterrows()):

                                    action_id = action["ActionID"]
                                    action_name = action["ActionName"]

                                    is_done = str(action["IsDone"]).lower() in ["yes", "true", "1"]

                                    done_date = action["DoneDate"]

                                    if pd.notna(done_date):
                                        done_date_display = pd.to_datetime(done_date).strftime("%d/%m/%Y")
                                    else:
                                        done_date_display = ""

                                    with checklist_cols[index % 4]:

                                        with st.container(border=True):

                                            st.markdown(f"**{action_name}**")

                                            if is_done:
                                                st.success("Done")
                                                st.caption(f"Done date: {done_date_display}")

                                            else:
                                                st.warning("Not Completed")

                                                selected_done_date = st.date_input(
                                                    "Done date",
                                                    value=pd.Timestamp.today().date(),
                                                    key=f"plot_checklist_date_{selected_structure_id}_{plot_id}_{action_id}"
                                                )

                                                if st.button(
                                                    "Mark as Done",
                                                    key=f"plot_checklist_done_{selected_structure_id}_{plot_id}_{action_id}"
                                                ):

                                                    plot_checklist_df.loc[
                                                        (plot_checklist_df["StructureID"] == selected_structure_id) &
                                                        (plot_checklist_df["PlotID"] == plot_id) &
                                                        (plot_checklist_df["ActionID"] == action_id),
                                                        "IsDone"
                                                    ] = "Yes"

                                                    plot_checklist_df.loc[
                                                        (plot_checklist_df["StructureID"] == selected_structure_id) &
                                                        (plot_checklist_df["PlotID"] == plot_id) &
                                                        (plot_checklist_df["ActionID"] == action_id),
                                                        "DoneDate"
                                                    ] = pd.to_datetime(selected_done_date)

                                                    with pd.ExcelWriter(
                                                        file_path,
                                                        engine="openpyxl",
                                                        mode="a",
                                                        if_sheet_exists="replace"
                                                    ) as writer:

                                                        structures_df.to_excel(writer, sheet_name="Structures", index=False)
                                                        plots_df.to_excel(writer, sheet_name="Plots", index=False)
                                                        structure_status_df.to_excel(writer, sheet_name="StructureStatus", index=False)
                                                        growing_status_df.to_excel(writer, sheet_name="PlotGrowingStatus", index=False)
                                                        action_definitions_df.to_excel(writer, sheet_name="ActionDefinitions", index=False)
                                                        structure_checklist_df.to_excel(writer, sheet_name="StructureChecklistActions", index=False)
                                                        plot_checklist_df.to_excel(writer, sheet_name="PlotChecklistActions", index=False)
                                                        plot_recurring_df.to_excel(writer, sheet_name="PlotRecurringActions", index=False)

                                                    st.rerun()

                        # ---------- Plot Recurring Actions ----------
                        if not plot_recurring_actions.empty:
                            st.markdown("### Recurring Actions")

                            for domain in plot_recurring_actions["Domain"].dropna().unique():

                                st.markdown(f"#### {domain}")

                                domain_actions = plot_recurring_actions[
                                    plot_recurring_actions["Domain"] == domain
                                ]

                                action_cols = st.columns(4)

                                for index, (_, action) in enumerate(domain_actions.iterrows()):

                                    action_id = action["ActionID"]
                                    action_name = action["ActionName"]
                                    harvest_warning = ""

                                    if "קטיף" in str(action_name):
                                        spray_actions = plot_recurring_actions[
                                            plot_recurring_actions["ActionName"].astype(str).str.contains("ריסוס", na=False)
                                        ]

                                        harvest_block_dates = []

                                        for _, spray_action in spray_actions.iterrows():
                                            spray_last_done = pd.to_datetime(
                                                spray_action["LastDoneDate"],
                                                errors="coerce"
                                            )

                                            harvest_waiting_days = pd.to_numeric(
                                                spray_action["HarvestWaitingDays"],
                                                errors="coerce"
                                            )

                                            if pd.notna(spray_last_done) and pd.notna(harvest_waiting_days):
                                                harvest_allowed_date = (
                                                    spray_last_done.normalize()
                                                    + pd.Timedelta(days=int(harvest_waiting_days))
                                                )

                                                if today < harvest_allowed_date:
                                                    harvest_block_dates.append(harvest_allowed_date)

                                        if harvest_block_dates:
                                            latest_harvest_allowed_date = max(harvest_block_dates)
                                            harvest_warning = (
                                                f"⛔ Harvest not allowed until "
                                                f"{latest_harvest_allowed_date.strftime('%d/%m/%Y')}"
                                            )
                                    frequency_days = action["FrequencyDays"]
                                    last_done_date = action["LastDoneDate"]

                                    if pd.notna(frequency_days):
                                        frequency_days = int(frequency_days)
                                    else:
                                        frequency_days = 0

                                    if pd.notna(last_done_date):
                                        last_done_timestamp = pd.to_datetime(last_done_date).normalize()
                                        last_done_display = last_done_timestamp.strftime("%d/%m/%Y")

                                        next_due_timestamp = last_done_timestamp + pd.Timedelta(days=frequency_days)
                                        next_due_display = next_due_timestamp.strftime("%d/%m/%Y")

                                        days_until_due = (next_due_timestamp - today).days

                                        if days_until_due > 2:
                                            status_type = "success"
                                            status_text = f"Next task in {days_until_due} days"

                                        elif days_until_due == 2:
                                            status_type = "warning"
                                            status_text = "Due in 2 days"

                                        elif days_until_due == 1:
                                            status_type = "warning"
                                            status_text = "Due tomorrow"

                                        elif days_until_due == 0:
                                            status_type = "warning"
                                            status_text = "Due today"

                                        else:
                                            status_type = "error"
                                            overdue_days = abs(days_until_due)
                                            status_text = f"{overdue_days} days overdue" if overdue_days > 1 else "1 day overdue"

                                    else:
                                        last_done_display = ""
                                        next_due_display = ""
                                        status_type = "error"
                                        status_text = "No last done date"

                                    with action_cols[index % 4]:

                                        with st.container(border=True):

                                            st.markdown(f"**{action_name}**")

                                            st.caption(f"Last done: {last_done_display}")

                                            st.caption(f"Next due: {next_due_display}")

                                            if status_type == "success":
                                                st.success(status_text)
                                            elif status_type == "warning":
                                                st.warning(status_text)
                                            else:
                                                st.error(status_text)
                                            if harvest_warning:
                                                st.markdown(
                                                    f"""
                                                    <div style="
                                                        color:#dc2626;
                                                        font-weight:700;
                                                        margin-top:10px;
                                                        margin-bottom:10px;
                                                        text-align:center;
                                                        font-size:15px;
                                                    ">
                                                        {harvest_warning}
                                                    </div>
                                                    """,
                                                    unsafe_allow_html=True
                                                )
                                            selected_done_date = st.date_input(
                                                "Done date",
                                                value=pd.Timestamp.today().date(),
                                                key=f"recurring_date_{selected_structure_id}_{plot_id}_{action_id}"
                                            )

                                            if st.button(
                                                "Update Action",
                                                key=f"recurring_update_{selected_structure_id}_{plot_id}_{action_id}"
                                            ):

                                                plot_recurring_df.loc[
                                                    (plot_recurring_df["StructureID"] == selected_structure_id) &
                                                    (plot_recurring_df["PlotID"] == plot_id) &
                                                    (plot_recurring_df["ActionID"] == action_id),
                                                    "LastDoneDate"
                                                ] = pd.to_datetime(selected_done_date)

                                                with pd.ExcelWriter(
                                                    file_path,
                                                    engine="openpyxl",
                                                    mode="a",
                                                    if_sheet_exists="replace"
                                                ) as writer:

                                                    structures_df.to_excel(writer, sheet_name="Structures", index=False)
                                                    plots_df.to_excel(writer, sheet_name="Plots", index=False)
                                                    structure_status_df.to_excel(writer, sheet_name="StructureStatus", index=False)
                                                    growing_status_df.to_excel(writer, sheet_name="PlotGrowingStatus", index=False)
                                                    action_definitions_df.to_excel(writer, sheet_name="ActionDefinitions", index=False)
                                                    structure_checklist_df.to_excel(writer, sheet_name="StructureChecklistActions", index=False)
                                                    plot_checklist_df.to_excel(writer, sheet_name="PlotChecklistActions", index=False)
                                                    plot_recurring_df.to_excel(writer, sheet_name="PlotRecurringActions", index=False)

                                                st.rerun()
            # ---------- Post-Planting → End of Cycle ----------
            plot_growing_rows = growing_status_df[
                growing_status_df["StructureID"] == selected_structure_id
            ]

            ready_for_end_cycle = False

            if not plot_growing_rows.empty:
                crop_ages = []

                for _, row in plot_growing_rows.iterrows():
                    planting_date_check = pd.to_datetime(
                        row["PlantingDate"],
                        errors="coerce"
                    )

                    if pd.notna(planting_date_check):
                        crop_ages.append((today - planting_date_check.normalize()).days)

                ready_for_end_cycle = (
                    len(crop_ages) > 0 and min(crop_ages) >= 140
                )

            if ready_for_end_cycle:

                st.markdown("---")
                st.subheader("🌿 End of Growing Cycle")

                st.info(
                    "The growing cycle has reached 140 days. "
                    "You can now move this structure to the end-of-cycle stage."
                )

                if st.button(
                    "Move to End of Cycle",
                    key=f"move_to_end_cycle_{selected_structure_id}"
                ):

                    structure_status_df.loc[
                        structure_status_df["StructureID"] == selected_structure_id,
                        "Classification"
                    ] = "End of Cycle"

                    end_cycle_actions = action_definitions_df[
                        (action_definitions_df["Classification"] == "End of Cycle") &
                        (action_definitions_df["TargetLevel"] == "Structure")
                    ]

                    for _, action_def in end_cycle_actions.iterrows():
                        action_id = action_def["ActionID"]

                        existing_action = (
                            (structure_checklist_df["StructureID"] == selected_structure_id) &
                            (structure_checklist_df["ActionID"] == action_id)
                        )

                        if not existing_action.any():
                            structure_checklist_df = pd.concat(
                                [
                                    structure_checklist_df,
                                    pd.DataFrame([{
                                        "StructureID": selected_structure_id,
                                        "ActionID": action_id,
                                        "IsDone": "No",
                                        "DoneDate": pd.NaT
                                    }])
                                ],
                                ignore_index=True
                            )

                    growing_status_df = growing_status_df[
                        growing_status_df["StructureID"] != selected_structure_id
                    ]

                    plot_checklist_df = plot_checklist_df[
                        plot_checklist_df["StructureID"] != selected_structure_id
                    ]

                    plot_recurring_df = plot_recurring_df[
                        plot_recurring_df["StructureID"] != selected_structure_id
                    ]

                    with pd.ExcelWriter(
                        file_path,
                        engine="openpyxl",
                        mode="a",
                        if_sheet_exists="replace"
                    ) as writer:
                        structures_df.to_excel(writer, sheet_name="Structures", index=False)
                        plots_df.to_excel(writer, sheet_name="Plots", index=False)
                        structure_status_df.to_excel(writer, sheet_name="StructureStatus", index=False)
                        growing_status_df.to_excel(writer, sheet_name="PlotGrowingStatus", index=False)
                        action_definitions_df.to_excel(writer, sheet_name="ActionDefinitions", index=False)
                        structure_checklist_df.to_excel(writer, sheet_name="StructureChecklistActions", index=False)
                        plot_checklist_df.to_excel(writer, sheet_name="PlotChecklistActions", index=False)
                        plot_recurring_df.to_excel(writer, sheet_name="PlotRecurringActions", index=False)

                    st.session_state.selected_structure = None
                    st.rerun()                                               