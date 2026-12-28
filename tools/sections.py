"""The eleven discipline folders under ``journals/`` and which venue belongs to each.

A pack lives at ``journals/<section>/<Pack>/``. The section comes from the venue's
``discipline`` label in ``venue_lib`` (fine-grained, used by the matcher), narrowed here
to the eleven a reader browses by. Where that label is too coarse — the natural-science
bundle spans six sections — ``BY_VENUE`` names the section outright.
``audit_repo.py`` fails when a pack sits in a folder its venue does not map to.
"""

from __future__ import annotations

# folder: (Chinese name, English name, flagship venues for the README table)
SECTIONS: dict[str, tuple[str, str, str]] = {
    "economics-business": ("经济与管理", "Economics & Business",
        "AER · QJE · JPE · Econometrica · JF · AMJ ·《经济研究》·《管理世界》"),
    "computer-science": ("计算机与 AI", "Computer Science & AI",
        "NeurIPS · ICML · ICLR · CVPR · ACL · KDD · CHI · SOSP ·《计算机学报》"),
    "social-sciences": ("社会科学", "Social Sciences",
        "ASR · AJS · APSR · AJPS · Psychological Science · Demography ·《社会学研究》"),
    "math-physical-sciences": ("数学与物理科学", "Mathematics & Physical Sciences",
        "Annals of Mathematics · PRL · JACS · Advanced Materials · Nature Physics"),
    "medicine": ("医学与健康", "Medicine & Health",
        "NEJM · The Lancet · JAMA · The BMJ · Nature Medicine · Circulation"),
    "agriculture-environment-earth": ("农业、环境与地球科学", "Agriculture, Environment & Earth",
        "ES&T · Nature Geoscience · Global Change Biology · Field Crops Research"),
    "life-sciences": ("生命科学", "Life Sciences",
        "Cell · Cancer Cell · Molecular Cell · Neuron · Immunity · Nature Genetics"),
    "engineering": ("工程与技术", "Engineering & Technology",
        "Proceedings of the IEEE · Automatica · Acta Materialia · Nature Electronics"),
    "humanities": ("人文学科", "Humanities",
        "AHR · PMLA · Mind · Critical Inquiry · The Art Bulletin"),
    "sport-science": ("体育科学", "Sport Science",
        "《体育科学》·《中国体育科技》·《北京体育大学学报》"),
    "multidisciplinary": ("综合与交叉", "Multidisciplinary",
        "Science · Nature · PNAS · Nature Communications · Science Advances"),
}

# Where each bundle's folder sits; its venues may be listed under other sections.
BUNDLE_SECTION = {
    "English-SocialScience-Journal-Skills": "economics-business",
    "Chinese-SocialScience-Journal-Skills": "economics-business",
    "English-NaturalScience-Journal-Skills": "multidisciplinary",
    "English-Humanities-Journal-Skills": "humanities",
    "Chinese-Sport-Science-Journal-Skills": "sport-science",
    "Computer-Science-Conference-Skills": "computer-science",
    "Engineering-Technology-Journal-Skills": "engineering",
    "Agriculture-Environment-Journal-Skills": "agriculture-environment-earth",
    "Clinical-Medicine-Journal-Skills": "medicine",
}

# First match on the start of the discipline label wins.
_BY_DISCIPLINE = [
    ("cs-ai", "computer-science"),
    ("economics", "economics-business"), ("econometrics", "economics-business"),
    ("finance", "economics-business"), ("accounting", "economics-business"),
    ("management", "economics-business"), ("marketing", "economics-business"),
    ("operations", "economics-business"), ("information-systems", "economics-business"),
    ("entrepreneurship", "economics-business"), ("international-business", "economics-business"),
    ("innovation", "economics-business"), ("law-and-economics", "economics-business"),
    ("development-studies", "economics-business"), ("statistics", "economics-business"),
    ("social-science (general)", "social-sciences"), ("social-science", "economics-business"),
    ("sociology", "social-sciences"), ("political-science", "social-sciences"),
    ("psychology", "social-sciences"), ("anthropology", "social-sciences"),
    ("communication", "social-sciences"), ("criminology", "social-sciences"),
    ("demography", "social-sciences"), ("education", "social-sciences"),
    ("geography", "social-sciences"), ("information-science", "social-sciences"),
    ("law", "social-sciences"), ("public-", "social-sciences"),
    ("art-history", "humanities"), ("history", "humanities"), ("humanities", "humanities"),
    ("linguistics", "humanities"), ("philosophy", "humanities"), ("religion", "humanities"),
    ("chemistry", "math-physical-sciences"), ("materials-science", "math-physical-sciences"),
    ("mathematics", "math-physical-sciences"), ("physics", "math-physical-sciences"),
    ("medicine", "medicine"), ("clinical-medicine", "medicine"),
    ("life-sciences", "life-sciences"), ("engineering", "engineering"),
    ("agriculture", "agriculture-environment-earth"), ("environment", "agriculture-environment-earth"),
    ("earth-science", "agriculture-environment-earth"), ("sport-science", "sport-science"),
]

_VENUES = {
    "math-physical-sciences": """
        accounts-of-chemical-research acs-catalysis acs-central-science acs-energy-letters
        acs-nano acta-mathematica advanced-energy-materials advanced-functional-materials
        advances-in-mathematics angewandte-chemie-international-edition
        annual-review-of-astronomy-and-astrophysics astronomy-and-astrophysics
        astrophysical-journal-letters chem chemical-reviews chemical-society-reviews
        classical-and-quantum-gravity communications-on-pure-and-applied-mathematics
        coordination-chemistry-reviews duke-mathematical-journal
        energy-and-environmental-science foundations-of-computational-mathematics
        geometry-and-topology inventiones-mathematicae jacs-au joule
        journal-of-high-energy-physics journal-of-the-american-mathematical-society
        living-reviews-in-relativity matter
        monthly-notices-of-the-royal-astronomical-society nature-astronomy nature-catalysis
        nature-chemistry nature-energy nature-materials nature-nanotechnology
        nature-photonics nature-physics nature-reviews-chemistry nature-reviews-materials
        nature-reviews-physics nature-synthesis new-journal-of-physics
        npj-computational-materials physics-reports prx-quantum
        reports-on-progress-in-physics reviews-of-modern-physics siam-review
        the-astronomical-journal the-astrophysical-journal""",
    "medicine": """
        annals-of-internal-medicine blood ca-a-cancer-journal-for-clinicians
        cancer-discovery circulation diabetes-care european-heart-journal gastroenterology
        gut journal-of-clinical-investigation journal-of-clinical-oncology
        journal-of-the-american-college-of-cardiology nature-medicine
        nature-reviews-drug-discovery plos-medicine science-translational-medicine the-bmj""",
    "life-sciences": """
        annual-review-of-ecology-evolution-and-systematics current-biology ecology-letters
        elife functional-ecology genome-biology global-ecology-and-biogeography immunity
        journal-of-ecology journal-of-experimental-medicine molecular-biology-and-evolution
        molecular-ecology molecular-psychiatry nature-biotechnology
        nature-ecology-and-evolution nature-genetics nature-immunology nature-methods
        nature-microbiology nature-neuroscience nature-structural-and-molecular-biology
        neuron nucleic-acids-research plos-biology science-immunology science-signaling
        the-embo-journal the-isme-journal trends-in-cognitive-sciences
        trends-in-ecology-and-evolution""",
    "agriculture-environment-earth": """
        atmospheric-chemistry-and-physics communications-earth-and-environment earths-future
        geophysical-research-letters journal-of-geophysical-research-atmospheres
        nature-climate-change nature-reviews-earth-and-environment nature-sustainability
        nature-water one-earth reviews-of-geophysics the-cryosphere water-research""",
    "computer-science": """
        ieee-transactions-on-pattern-analysis-and-machine-intelligence
        journal-of-machine-learning-research journal-of-the-acm nature-machine-intelligence
        science-robotics siam-journal-on-computing""",
    "multidisciplinary": """
        bulletin-of-chinese-academy-of-sciences national-science-review nature
        nature-communications nature-human-behaviour nature-reviews-methods-primers pnas
        pnas-nexus science science-advances the-innovation""",
    "engineering": """
        ieee-journal-on-selected-areas-in-communications ieee-transactions-on-communications
        ieee-transactions-on-wireless-communications""",
    "sport-science": """
        journal-of-physical-education journal-of-xian-physical-education-university""",
    "social-sciences": """
        e-government journal-of-public-management social-security-studies""",
}
BY_VENUE = {venue: section for section, venues in _VENUES.items() for venue in venues.split()}


def section_of(row: dict) -> str:
    """Section folder of a ``venue-index.tsv`` row."""
    if row["venue_type"] == "conference":
        return "computer-science"
    if row["venue_id"] in BY_VENUE:
        return BY_VENUE[row["venue_id"]]
    for prefix, section in _BY_DISCIPLINE:
        if row["discipline"].startswith(prefix):
            return section
    raise KeyError(f"{row['venue_id']}: no section for discipline {row['discipline']!r}; "
                   "add it to tools/sections.py")
