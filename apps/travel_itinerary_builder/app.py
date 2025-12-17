import streamlit as st
import sys
import os

# Allow imports from project root
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from utils.llm_client import GeminiClient
from utils.itinerary_helper import build_itinerary_prompt, validate_inputs


# ---------------- STABLE IMAGE HANDLER ----------------
def show_hero_image(destination: str):
    """
    Uses high-quality, stable Unsplash images.
    """
    images = {
        "goa": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e",
        "bali": "https://images.unsplash.com/photo-1501785888041-af3ef285b470",
        "kashmir": "https://images.unsplash.com/photo-1566837945700-30057527ade0",
        "rishikesh": "https://images.unsplash.com/photo-1621419202947-0b7b9e63e1b3",
        "paris": "https://images.unsplash.com/photo-1502602898657-3e91760cbb34",
        "london": "https://images.unsplash.com/photo-1469474968028-56623f02e42e",
    }

    img = images.get(
        destination.lower(),
        "https://images.unsplash.com/photo-1500835556837-99ac94a94552"
    )

    st.image(img, use_container_width=True)


def main():
    # ---------------- PAGE CONFIG ----------------
    st.set_page_config(
        page_title="AI Travel Itinerary Builder",
        page_icon="✈️",
        layout="centered"
    )

    # ---------------- HERO SECTION ----------------
    st.markdown(
        """
        <div style="text-align:center; padding-top:20px;">
            <h1 style="font-weight:700;">✈️ AI Travel Itinerary Builder</h1>
            <p style="font-size:18px; color:#6b7280;">
                Thoughtfully designed trips, powered by Generative AI
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------- INTRO CARD ----------------
    st.info(
        "🌍 Discover beautifully planned journeys tailored to your destination, "
        "budget, and travel style — in seconds."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------- INPUT SECTION ----------------
    st.subheader("🧳 Plan Your Trip")

    destination = st.text_input(
        "📍 Destination",
        placeholder="Goa, Bali, Kashmir, Paris, London..."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        travellers = st.number_input(
            "👥 Travellers",
            min_value=1,
            value=2
        )

    with col2:
        days = st.number_input(
            "📅 Days",
            min_value=1,
            value=3
        )

    with col3:
        budget = st.selectbox(
            "💰 Budget",
            ["Low", "Medium", "High"]
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------- CTA BUTTON ----------------
    if st.button("✨ Create My Itinerary", use_container_width=True):
        valid, msg = validate_inputs(destination, budget, travellers, days)

        if not valid:
            st.warning(msg)
            return

        # ---------------- HERO IMAGE ----------------
        show_hero_image(destination)

        # ---------------- AI GENERATION ----------------
        with st.spinner("✍️ Designing your travel experience..."):
            try:
                prompt = build_itinerary_prompt(
                    destination=destination.strip(),
                    budget=budget,
                    travelers=travellers,
                    days=days
                )

                client = GeminiClient()
                itinerary = client.ask(prompt)

            except Exception as e:
                st.error("❌ Unable to generate itinerary")
                st.exception(e)
                return

        st.markdown("<br>", unsafe_allow_html=True)

        # ---------------- OUTPUT SECTION ----------------
        st.subheader("🗺️ Your Personalized Itinerary")

        with st.container():
            st.markdown(
                f"""
                <div style="
                    background-color:#f9fafb;
                    padding:28px;
                    border-radius:16px;
                    line-height:1.8;
                    font-size:16px;
                    color:#111827;
                ">
                {itinerary}
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("<br>", unsafe_allow_html=True)

        # ---------------- TIPS SECTION ----------------
        st.subheader("💡 Smart Travel Tips")

        colA, colB = st.columns(2)

        with colA:
            st.success(
                "🌞 Stay hydrated\n"
                "🧴 Carry sunscreen\n"
                "🚌 Prefer local transport"
            )

        with colB:
            st.success(
                "📱 Save emergency contacts\n"
                "🕒 Confirm timings locally\n"
                "🎒 Pack light & comfortable"
            )

    # ---------------- FOOTER ----------------
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.caption(
        "🚀 Built by Deepali· "
        "Designed for real users"
    )


if __name__ == "__main__":
    main()
