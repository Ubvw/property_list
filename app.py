from __future__ import annotations

import pandas as pd
import streamlit as st

COLUMNS = ["property_name", "nightly_rate", "currency", "neighborhood", "notes"]
CURRENCIES = ["USD", "EUR", "GBP", "CAD", "AUD", "JPY", "CHF", "Other"]


def empty_df() -> pd.DataFrame:
    return pd.DataFrame(columns=COLUMNS)


def init_session_state() -> None:
    if "df" not in st.session_state:
        st.session_state.df = empty_df()


def normalize_df(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for col in COLUMNS:
        if col not in out.columns:
            out[col] = pd.NA
    out = out[COLUMNS]
    out["nightly_rate"] = pd.to_numeric(out["nightly_rate"], errors="coerce")
    out["property_name"] = out["property_name"].astype(str).replace({"nan": ""})
    out["neighborhood"] = out["neighborhood"].astype(str).replace({"nan": ""})
    out["notes"] = out["notes"].astype(str).replace({"nan": ""})
    out["currency"] = out["currency"].astype(str).replace({"nan": ""})
    return out


def warn_invalid_rates(df: pd.DataFrame) -> None:
    name_nonempty = df["property_name"].str.strip().ne("")
    bad_rate = df["nightly_rate"].isna()
    if (name_nonempty & bad_rate).any():
        st.warning(
            "Some rows have a property name but an invalid nightly rate. "
            "Fix those cells for correct filtering and sorting."
        )


def apply_filters(df: pd.DataFrame) -> pd.DataFrame:
    f = df

    q = st.session_state.get("filter_name_sub", "").strip().lower()
    if q:
        f = f[f["property_name"].str.lower().str.contains(q, na=False)]

    if st.session_state.get("filter_use_min", False):
        lo = float(st.session_state.get("filter_min_val", 0.0))
        f = f[f["nightly_rate"].notna() & (f["nightly_rate"] >= lo)]

    if st.session_state.get("filter_use_max", False):
        hi = float(st.session_state.get("filter_max_val", 0.0))
        f = f[f["nightly_rate"].notna() & (f["nightly_rate"] <= hi)]

    hoods = st.session_state.get("filter_neighborhoods", [])
    if hoods:
        f = f[f["neighborhood"].isin(hoods)]

    cur = st.session_state.get("filter_currencies", [])
    if cur:
        f = f[f["currency"].isin(cur)]

    return f


def main() -> None:
    st.set_page_config(page_title="Property list", layout="wide")
    init_session_state()

    st.title("Airbnb-style property list")
    st.caption(
        "Edit listings in the table below (add/remove rows). "
        "Use the sidebar to filter. Sort by clicking column headers in the preview."
    )

    with st.sidebar:
        st.subheader("Filters")

        st.text_input(
            "Property name contains",
            key="filter_name_sub",
            placeholder="Case-insensitive substring",
        )

        st.checkbox("Apply minimum nightly rate", key="filter_use_min")
        st.number_input(
            "Minimum nightly rate",
            min_value=0.0,
            step=1.0,
            key="filter_min_val",
            disabled=not st.session_state.get("filter_use_min", False),
        )

        st.checkbox("Apply maximum nightly rate", key="filter_use_max")
        st.number_input(
            "Maximum nightly rate",
            min_value=0.0,
            step=1.0,
            key="filter_max_val",
            disabled=not st.session_state.get("filter_use_max", False),
        )

        df_work = normalize_df(st.session_state.df)

        hood_opts = sorted(
            {
                h.strip()
                for h in df_work["neighborhood"].tolist()
                if isinstance(h, str) and h.strip()
            }
        )
        if hood_opts:
            st.multiselect(
                "Neighborhood",
                options=hood_opts,
                key="filter_neighborhoods",
            )
        else:
            st.session_state["filter_neighborhoods"] = []

        cur_opts = sorted(
            {
                c.strip()
                for c in df_work["currency"].tolist()
                if isinstance(c, str) and c.strip()
            }
        )
        if len(cur_opts) > 1:
            st.multiselect(
                "Currency",
                options=cur_opts,
                key="filter_currencies",
            )
        else:
            st.session_state["filter_currencies"] = []

        st.divider()
        if st.button("Reset filters", use_container_width=True):
            for k, default in (
                ("filter_name_sub", ""),
                ("filter_use_min", False),
                ("filter_min_val", 0.0),
                ("filter_use_max", False),
                ("filter_max_val", 0.0),
                ("filter_neighborhoods", []),
                ("filter_currencies", []),
            ):
                st.session_state[k] = default
            st.rerun()

        if st.button("Clear all rows", use_container_width=True):
            st.session_state.df = empty_df()
            st.rerun()

    column_config = {
        "property_name": st.column_config.TextColumn(
            "Property name",
            help="Listing title or short label",
            required=True,
        ),
        "nightly_rate": st.column_config.NumberColumn(
            "Nightly rate",
            help="Price per night (numeric)",
            min_value=0.0,
            step=1.0,
            format="%.2f",
        ),
        "currency": st.column_config.SelectboxColumn(
            "Currency",
            help="Currency for the nightly rate",
            options=CURRENCIES,
            default="USD",
            required=True,
        ),
        "neighborhood": st.column_config.TextColumn(
            "Neighborhood",
            help="Area or district (optional)",
        ),
        "notes": st.column_config.TextColumn(
            "Notes",
            help="Short free-text notes",
        ),
    }

    st.subheader("Edit listings")
    edited = st.data_editor(
        st.session_state.df,
        num_rows="dynamic",
        column_config=column_config,
        hide_index=True,
        use_container_width=True,
        key="listings_editor",
    )

    df_norm = normalize_df(edited)
    warn_invalid_rates(df_norm)
    st.session_state.df = df_norm

    filtered = apply_filters(df_norm)
    st.subheader("Preview (sortable & filtered)")
    if filtered.empty:
        st.info("No rows match the current filters.")
    else:
        st.dataframe(filtered, use_container_width=True, hide_index=True)


if __name__ == "__main__":
    main()
