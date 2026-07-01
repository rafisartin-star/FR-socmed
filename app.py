import html
import random
import textwrap
from dataclasses import dataclass

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Franchise Ready AU Content Generator",
    page_icon="FR",
    layout="wide",
)


AUDIENCES = {
    "Emerging Franchisor": {
        "stage": "successful business owner considering franchising for the first time",
        "anxiety": "Am I actually ready for this?",
        "stakes": "protect what you have built before handing it to someone else",
        "voice_hook": "Most founders at your stage feel exactly this.",
    },
    "Established Franchisor": {
        "stage": "franchisor already operating multiple units and preparing for the next leap",
        "anxiety": "Is my system ready to scale further?",
        "stakes": "grow your network without turning momentum into avoidable risk",
        "voice_hook": "At this stage in a network's growth, the small gaps start getting expensive.",
    },
}


TOPICS = {
    "Hands On Consultancy": {
        "symptom": "the plan looks right on paper, but the founder still feels alone in the hard decisions",
        "insight": "hands-on support means staying close enough to see the decisions that do not show up in a template",
        "proof": "This is what hands-on consultancy actually looks like in practice.",
        "action": "bring the real operating questions into the room before the franchise documents do the talking",
    },
    "Global Reach": {
        "symptom": "growth into a new market looks exciting until the local assumptions start to shift",
        "insight": "what works in one market has to be translated, not copied",
        "proof": "Our team has operated across SEA, the Middle East, the UK and beyond.",
        "action": "test the model against the market before asking franchisees to carry it",
    },
    "Award Winning Consultancy": {
        "symptom": "every consultant says they know franchising, but proof matters when the stakes are high",
        "insight": "recognition matters most when it reflects work that has held up in the real world",
        "proof": "The market has recognised the work, but the work is still about founder clarity.",
        "action": "choose support that can point to outcomes, not just promises",
    },
    "Doug's Journey": {
        "symptom": "franchising advice can feel distant when it comes from people who have never sat in the seat",
        "insight": "Doug has sat on both sides of the franchise table, as franchisor and franchisee",
        "proof": "That dual perspective shapes the questions we ask and the risks we look for.",
        "action": "learn from someone who understands the decision from both sides",
    },
    "300+ Brands Helped": {
        "symptom": "founders often feel their situation is unique, then discover the same patterns appear again and again",
        "insight": "after 300+ brands, the patterns are easier to spot early",
        "proof": "We have guided more than 300 brands through decisions like this.",
        "action": "use pattern recognition before the cost of learning gets higher",
    },
    "Franchise Readiness": {
        "symptom": "the business is working, but the founder is not sure if it is ready to be replicated",
        "insight": "readiness is less about demand and more about whether the model can survive without the founder in every detail",
        "proof": "The honest answer is sometimes: not yet. And that is fixable.",
        "action": "find the gaps before the first franchisee finds them for you",
    },
    "Systemising Before Scaling": {
        "symptom": "what is in the founder's head has not fully made it onto paper",
        "insight": "systems are not admin; they are how the brand protects consistency at distance",
        "proof": "Expansion without preparation is just risk.",
        "action": "document the decisions that make the business work before scaling them",
    },
    "Choosing Franchisees": {
        "symptom": "the wrong first franchisee can teach the network the wrong lessons",
        "insight": "recruitment is not about finding interest; it is about finding alignment",
        "proof": "We ask the questions that are easier not to ask.",
        "action": "define the right fit before the sales conversation begins",
    },
    "Founder Success": {
        "symptom": "growth can start to feel like pressure instead of possibility",
        "insight": "the best franchise strategy keeps the founder's future in view, not just the network map",
        "proof": "We are not just building systems. We are building someone's future.",
        "action": "make the next step clearer, calmer and more deliberate",
    },
    "International Expansion": {
        "symptom": "overseas expansion can make a proven model feel unproven again",
        "insight": "international growth asks whether the system is strong enough to travel",
        "proof": "The brands that succeed internationally prepare before the opportunity arrives.",
        "action": "pressure-test the model before entering a new market",
    },
    "Territory Planning": {
        "symptom": "territories can look fair on a map and still fail in the field",
        "insight": "good territory planning looks at behaviour, access, demand and future network shape",
        "proof": "Most franchisors only check part of the picture.",
        "action": "review the territory logic before it becomes a long-term constraint",
    },
    "Protecting What You've Built": {
        "symptom": "the founder wants growth, but not at the cost of the brand they fought to build",
        "insight": "protection starts before recruitment, in the model, systems and expectations",
        "proof": "What is in your head needs to be on paper first.",
        "action": "turn founder instinct into a system others can follow",
    },
    "Scaling with Confidence": {
        "symptom": "the opportunity is there, but confidence has to be earned before the next move",
        "insight": "confidence comes from knowing the model, the numbers and the support structure can hold",
        "proof": "We help business owners franchise with confidence.",
        "action": "make growth a considered decision, not a leap of faith",
    },
}


FORMAT_GUIDANCE = {
    "Direct to Camera": {
        "script_label": "Direct-to-camera script",
        "pace": "Short spoken paragraphs. Warm, direct and conversational.",
        "slide_count": 5,
    },
    "Carousel": {
        "script_label": "Carousel narrative",
        "pace": "One clear idea per slide. Strong first slide, calm proof, useful close.",
        "slide_count": 7,
    },
    "B-roll": {
        "script_label": "Voiceover and shot direction",
        "pace": "Concise voiceover with practical visual cues.",
        "slide_count": 5,
    },
    "Text Post": {
        "script_label": "Text-only post",
        "pace": "Punchy LinkedIn-style writing with short lines and one idea per paragraph.",
        "slide_count": 4,
    },
}


HOOKS = {
    "Question": [
        "How do you know if your business is actually ready to franchise?",
        "What is the decision most founders delay for too long?",
        "Is your network ready for the next stage, or just moving fast?",
    ],
    "Contrarian": [
        "Franchising is not the next step for every successful business.",
        "The first franchisee is not the milestone. The system behind them is.",
        "More enquiries do not mean your franchise model is ready.",
    ],
    "Story": [
        "We once met a founder who had every answer in their head and almost none of it on paper.",
        "Doug has sat on both sides of the franchise table, and that changes the questions we ask.",
        "After 300+ brands, the same quiet pattern keeps showing up.",
    ],
    "Number": [
        "There are 3 questions we ask before a founder franchises.",
        "After 300+ brands, these 5 signs tell us a model needs work.",
        "Before you scale, check these 4 parts of the system.",
    ],
    "Negative": [
        "Do not franchise just because people are asking to buy in.",
        "The most expensive franchise mistake usually happens before the first agreement is signed.",
        "Expansion without preparation is just risk.",
    ],
}


@dataclass(frozen=True)
class GeneratedContent:
    headline: str
    full_script: str
    carousel_slides: str
    linkedin_caption: str
    instagram_caption: str
    cta: str
    thumbnail_text: str


def clean_block(text: str) -> str:
    return textwrap.dedent(text).strip()


def make_headline(audience: str, topic: str, hook: str, rng: random.Random) -> str:
    topic_data = TOPICS[topic]
    audience_data = AUDIENCES[audience]
    hook_line = rng.choice(HOOKS[hook])
    options = [
        hook_line,
        f"{topic}: what founders need to know before the next move",
        f"The quiet risk behind {topic.lower()}",
        f"Before you scale: {topic.lower()} needs clarity",
        f"{audience}: {topic.lower()} without the guesswork",
        f"{audience_data['anxiety']} Start here.",
    ]
    if hook == "Question":
        options.append(f"Is {topic.lower()} the gap holding your growth back?")
    if hook == "Number":
        options.append(f"3 signs your {topic.lower()} needs attention before you scale")
    if hook == "Negative":
        options.append(f"Do not ignore this {topic.lower()} risk")
    return rng.choice(options)


def make_script(audience: str, topic: str, format_name: str, hook: str, rng: random.Random) -> str:
    a = AUDIENCES[audience]
    t = TOPICS[topic]
    f = FORMAT_GUIDANCE[format_name]
    opening = rng.choice(HOOKS[hook])

    if format_name == "B-roll":
        return clean_block(
            f"""
            {f['script_label']}

            Shot 1: Founder reviewing notes, operations manual or store footage.
            Voiceover: {opening}

            Shot 2: Team working through a practical planning session.
            Voiceover: For a {a['stage']}, the real question is not whether growth is possible. It is whether the model is ready to carry that growth.

            Shot 3: Close-up of systems, territory maps or franchise planning documents.
            Voiceover: The symptom we often see is simple: {t['symptom']}.

            Shot 4: Consultant and founder in conversation.
            Voiceover: {t['insight'].capitalize()}. {t['proof']}

            Shot 5: Calm closing shot of the founder walking through the business.
            Voiceover: If this sounds familiar, the next step is not pressure. It is clarity. {t['action'].capitalize()}.
            """
        )

    if format_name == "Text Post":
        return clean_block(
            f"""
            {opening}

            Most founders do not arrive with a neat franchise problem.

            They arrive with a feeling.

            {a['anxiety']}

            Underneath that question is usually something practical: {t['symptom']}.

            The answer is not to rush the documents, sell harder, or assume the model will work because the original business works.

            {t['insight'].capitalize()}.

            We have seen this across more than 300 brands. The strongest franchisors are rarely the ones who move fastest. They are the ones who get clear before they grow.

            {t['proof']}

            If this is where you are right now, the work is fixable. But it has to be looked at before scale makes the gap more expensive.
            """
        )

    return clean_block(
        f"""
        {f['script_label']}

        {opening}

        If you are a {a['stage']}, this question matters because the stakes are real: you are trying to {a['stakes']}.

        Here is the symptom we look for first:
        {t['symptom'].capitalize()}.

        That does not mean the opportunity is wrong. It means the model needs clearer thinking before it carries more weight.

        {t['insight'].capitalize()}.

        At Franchise Ready AU, we have guided more than 300 brands through decisions like this. Doug has sat on both sides of the franchise table, as franchisor and franchisee, so our work is practical, not theoretical.

        {t['proof']}

        The next step is simple: {t['action']}.

        If this sounds like where you are right now, let's have a conversation. No pitch. Just clarity.
        """
    )


def make_carousel(audience: str, topic: str, hook: str, rng: random.Random) -> str:
    a = AUDIENCES[audience]
    t = TOPICS[topic]
    first = rng.choice(HOOKS[hook])
    slides = [
        ("Slide 1", first),
        ("Slide 2", f"The real concern: {a['anxiety']}"),
        ("Slide 3", f"What we often see: {t['symptom'].capitalize()}."),
        ("Slide 4", f"The shift: {t['insight'].capitalize()}."),
        ("Slide 5", "Proof matters. We have seen the patterns across 300+ brands, not just in theory."),
        ("Slide 6", f"The practical next step: {t['action'].capitalize()}."),
        ("Slide 7", "Franchise with confidence. Start with clarity."),
    ]
    return "\n\n".join(f"{label}\n{copy}" for label, copy in slides)


def make_linkedin(audience: str, topic: str, hook: str, rng: random.Random) -> str:
    a = AUDIENCES[audience]
    t = TOPICS[topic]
    opener = rng.choice(HOOKS[hook])
    return clean_block(
        f"""
        {opener}

        For a {a['stage']}, the answer usually starts with one practical question:

        What needs to be clearer before growth puts pressure on the model?

        In our work across 300+ brands, we have seen this pattern often: {t['symptom']}.

        {t['insight'].capitalize()}.

        The honest answer may be "not yet". That is not failure. It is useful information.

        If this sounds familiar, let's find out what needs to happen next.
        """
    )


def make_instagram(audience: str, topic: str, hook: str, rng: random.Random) -> str:
    a = AUDIENCES[audience]
    t = TOPICS[topic]
    opener = rng.choice(HOOKS[hook])
    return clean_block(
        f"""
        {opener}

        If you are thinking about franchising, clarity comes before scale.

        The gap is often this: {t['symptom']}.

        We help founders work through that gap with practical, hands-on guidance grounded in 300+ brands.

        Save this if franchising is on your horizon.

        #franchising #franchiseaustralia #businessgrowth #franchiseready #founders
        """
    )


def make_cta(audience: str, topic: str, rng: random.Random) -> str:
    options = [
        "If this sounds like where you are right now, let's have a conversation. No pitch, just clarity.",
        "Let's find out if you are ready, together.",
        "Bring us the question you are sitting with. We will help you make the next step clearer.",
        f"If {topic.lower()} is on your mind, start with a readiness conversation.",
    ]
    if audience == "Established Franchisor":
        options.append("If your network is ready for the next leap, let's pressure-test the plan before you move.")
    return rng.choice(options)


def make_thumbnail(topic: str, hook: str, rng: random.Random) -> str:
    options = {
        "Question": [f"READY FOR {topic.upper()}?", "ARE YOU ACTUALLY READY?", "WHAT NEEDS TO BE CLEAR?"],
        "Contrarian": ["SCALE IS NOT THE FIRST STEP", "GROWTH NEEDS CLARITY", "NOT EVERY MODEL IS READY"],
        "Story": ["WHAT 300+ BRANDS TAUGHT US", "BOTH SIDES OF THE TABLE", "THE PATTERN WE KEEP SEEING"],
        "Number": ["3 QUESTIONS BEFORE YOU SCALE", "5 SIGNS TO CHECK FIRST", "4 GAPS TO FIX"],
        "Negative": ["DO NOT SCALE THIS YET", "THE COSTLY GAP", "EXPANSION WITHOUT PREPARATION"],
    }
    return rng.choice(options[hook])


def generate_content(audience: str, topic: str, format_name: str, hook: str) -> GeneratedContent:
    seed = f"{audience}|{topic}|{format_name}|{hook}|{random.random()}"
    rng = random.Random(seed)
    return GeneratedContent(
        headline=make_headline(audience, topic, hook, rng),
        full_script=make_script(audience, topic, format_name, hook, rng),
        carousel_slides=make_carousel(audience, topic, hook, rng),
        linkedin_caption=make_linkedin(audience, topic, hook, rng),
        instagram_caption=make_instagram(audience, topic, hook, rng),
        cta=make_cta(audience, topic, rng),
        thumbnail_text=make_thumbnail(topic, hook, rng),
    )


def copy_block(label: str, value: str, height: int = 190) -> None:
    safe_label = html.escape(label)
    safe_value = html.escape(value)
    element_id = safe_label.lower().replace(" ", "_").replace("&", "and")
    component = f"""
    <div style="font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;">
      <div style="display:flex; justify-content:space-between; align-items:center; gap:12px; margin-bottom:8px;">
        <strong style="font-size:14px; color:#17202a;">{safe_label}</strong>
        <button
          id="{element_id}_button"
          onclick="
            const area = document.getElementById('{element_id}');
            area.focus();
            area.select();
            const copied = document.execCommand('copy');
            const status = document.getElementById('{element_id}_status');
            status.textContent = copied ? 'Copied' : 'Select text to copy';
            setTimeout(() => status.textContent = '', 1600);
          "
          style="border:1px solid #d2dae5; background:#ffffff; border-radius:6px; padding:7px 10px; cursor:pointer; color:#17202a;"
        >Copy</button>
      </div>
      <textarea
        id="{element_id}"
        style="width:100%; height:{height}px; box-sizing:border-box; resize:vertical; border:1px solid #d2dae5; border-radius:8px; padding:12px; font:14px/1.5 Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; color:#17202a; background:#fbfcfd;"
      >{safe_value}</textarea>
      <div id="{element_id}_status" style="height:18px; font-size:12px; color:#2f7d4f; margin-top:4px;"></div>
    </div>
    """
    components.html(component, height=height + 78)


st.markdown(
    """
    <style>
    .stApp {
        background: #f6f8fa;
        color: #17202a;
    }
    div[data-testid="stVerticalBlock"] > div:has(.generator-panel) {
        background: #ffffff;
        border: 1px solid #dfe5ec;
        border-radius: 8px;
        padding: 18px;
    }
    .brand-kicker {
        color: #5f6f7f;
        font-size: 0.9rem;
        margin-bottom: 0.25rem;
    }
    .app-title {
        font-size: 2rem;
        line-height: 1.15;
        margin: 0 0 0.4rem 0;
        color: #17202a;
    }
    .app-subtitle {
        color: #475766;
        font-size: 1rem;
        max-width: 760px;
    }
    .note {
        border-left: 4px solid #2f7d4f;
        background: #ffffff;
        padding: 12px 14px;
        border-radius: 6px;
        color: #31404d;
        margin-top: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown('<div class="brand-kicker">Franchise Ready AU</div>', unsafe_allow_html=True)
st.markdown('<h1 class="app-title">Content Generator</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="app-subtitle">Create clear, founder-facing content in the Franchise Ready AU voice: authoritative but human, practical, warm and grounded in real proof.</p>',
    unsafe_allow_html=True,
)

left, right = st.columns([0.36, 0.64], gap="large")

with left:
    st.markdown('<div class="generator-panel"></div>', unsafe_allow_html=True)
    audience = st.selectbox("Audience", list(AUDIENCES.keys()))
    topic = st.selectbox("Topic", list(TOPICS.keys()))
    format_name = st.selectbox("Format", list(FORMAT_GUIDANCE.keys()))
    hook = st.selectbox("Hook", list(HOOKS.keys()))

    st.markdown(
        """
        <div class="note">
        Lead with the founder's symptom. Keep it jargon-free. Use proof, not hype.
        </div>
        """,
        unsafe_allow_html=True,
    )

    generate = st.button("Generate", type="primary", use_container_width=True)

if "content" not in st.session_state:
    st.session_state.content = generate_content(audience, topic, format_name, hook)

if generate:
    st.session_state.content = generate_content(audience, topic, format_name, hook)

content = st.session_state.content

with right:
    st.subheader("Generated Content")
    copy_block("Headline", content.headline, 95)
    copy_block("Full Script", content.full_script, 310)
    copy_block("Carousel Slides", content.carousel_slides, 300)
    copy_block("LinkedIn Caption", content.linkedin_caption, 250)
    copy_block("Instagram Caption", content.instagram_caption, 230)
    copy_block("CTA", content.cta, 105)
    copy_block("Thumbnail Text", content.thumbnail_text, 95)
