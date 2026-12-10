peptides = [
    ["CJC-1295 (without DAC)", "Growth Hormone",
     "A modified GHRH peptide that stimulates the pituitary gland to release natural growth hormone. Commonly called Modified GRF 1-29, it is designed to resist enzymatic breakdown and produce a relatively short-acting GH response."],

    ["CJC-1295 (with DAC)", "Growth Hormone",
     "A modified GHRH peptide with an estimated half-life of 6-8 days. Its Drug Affinity Complex (DAC) allows it to bind to albumin in the blood, significantly extending its duration of action and increasing GH and IGF-1 levels for several days."],

    ["Ipamorelin", "Growth Hormone",
     "A growth hormone-releasing peptide (GHRP) that stimulates natural GH secretion by activating ghrelin receptors. It is relatively selective for GH release and is frequently discussed alongside CJC-1295 because the two peptides target different hormonal signaling pathways."],

    ["IGF-1 LR3", "Growth Factor",
     "A modified version of insulin-like growth factor 1 containing 83 amino acids. It activates IGF-1 receptors involved in cell growth, protein synthesis, and tissue development. Its modified structure reduces binding to certain IGF-binding proteins, altering its biological activity."],

    ["GHRP-6", "Growth Hormone",
     "A synthetic growth hormone-releasing peptide that activates ghrelin receptors to stimulate GH secretion. It can also increase appetite by influencing hunger-related signaling pathways and has been studied for its effects on growth hormone regulation."],

    ["GHRP-2", "Growth Hormone",
     "A synthetic peptide that stimulates growth hormone release through activation of ghrelin receptors in the hypothalamus and pituitary gland. Research has also observed changes in other hormones, including cortisol and prolactin, following administration."],

    ["Hexarelin", "Growth Hormone",
     "A synthetic growth hormone secretagogue that stimulates GH release by binding to ghrelin receptors. It has been investigated for its hormonal effects and possible cardiovascular activity, although its potential therapeutic applications remain under research."],

    ["Tesamorelin", "Growth Hormone",
     "A synthetic analog of growth hormone-releasing hormone that stimulates the pituitary gland to release GH, increasing circulating IGF-1 levels. It is FDA-approved for reducing excess abdominal fat in adults with HIV-associated lipodystrophy."],

    ["Sermorelin", "Growth Hormone",
     "A synthetic peptide consisting of the first 29 amino acids of natural growth hormone-releasing hormone. It activates GHRH receptors in the pituitary gland, stimulating the body's own production and release of growth hormone."],

    ["Kisspeptin-10", "Reproductive Hormones",
     "A peptide that regulates reproductive hormone signaling by stimulating gonadotropin-releasing hormone (GnRH) neurons in the hypothalamus. This can increase the release of luteinizing hormone (LH) and follicle-stimulating hormone (FSH), which regulate testosterone production and reproductive function."],

    ["Semax", "Neurological",
     "A synthetic peptide derived from a fragment of adrenocorticotropic hormone (ACTH). It has been investigated for possible effects on memory, learning, and neurological protection, including its influence on neurotransmitter activity and brain signaling pathways."],

    ["Selank", "Neurological",
     "A synthetic peptide derived from the naturally occurring peptide tuftsin. It has been investigated for potential anxiety-reducing effects and its interactions with GABA-related signaling pathways, which help regulate neuronal activity and emotional responses."],

    ["BPC-157", "Tissue Repair",
     "An experimental 15-amino-acid peptide studied for its potential effects on tissue repair and inflammation. Animal research has investigated its influence on blood vessel formation and the healing of tendons, ligaments, and muscles, but reliable human clinical evidence remains limited."],

    ["GHK-Cu", "Skin and Tissue",
     "A naturally occurring tripeptide that binds to copper ions and participates in processes associated with tissue maintenance and repair. Research has investigated its effects on collagen production, skin regeneration, wound healing, and the remodeling of connective tissue."],

    ["MOTS-c", "Metabolism",
     "A mitochondrial-derived peptide involved in regulating cellular energy metabolism and responses to metabolic stress. Research suggests it influences AMPK signaling, glucose metabolism, and insulin sensitivity, with most therapeutic findings coming from preclinical studies."],

    ["Epitalon", "Aging Research",
     "A synthetic peptide consisting of four amino acids that has been investigated in aging-related research. Laboratory studies have examined its possible influence on telomerase activity and telomere length, although it has not been proven to extend human lifespan."],

    ["DSIP", "Sleep Research",
     "Delta sleep-inducing peptide is a naturally occurring peptide originally investigated for its possible involvement in sleep regulation. Researchers have studied its effects on sleep patterns and neurological signaling, but findings have been inconsistent and its exact biological role remains uncertain."],

    ["KPV", "Inflammation",
     "A three-amino-acid peptide derived from the end of alpha-melanocyte-stimulating hormone (alpha-MSH). It has demonstrated anti-inflammatory activity in laboratory and animal studies, particularly in research involving intestinal inflammation and immune signaling."],

    ["AOD-9604", "Metabolism",
     "A modified fragment of human growth hormone developed to investigate the hormone's effects on fat metabolism. It has been studied for possible effects on fat breakdown and obesity, but clinical research has not established it as an effective weight-loss treatment."],

    ["Thymosin Alpha-1", "Immune System",
     "A naturally occurring peptide involved in regulating immune system activity. It influences the function of immune cells, including T cells and dendritic cells, and has been investigated for potential applications involving infections, inflammation, and immune regulation."]
]


# Descriptions of peptides made with ChatGPT


def find_peptide(name, database):
    for peptide in database:
        if name.lower() == peptide[0].lower():
            return peptide


user_input = input("Enter peptide name or 'list': ")

if user_input.lower() == "list":
    for peptide in peptides:
        print(peptide[0])
else:
    result = find_peptide(user_input, peptides)

    if result:
        print("Name:", result[0])
        print("Category:", result[1])
        print("Description:", result[2])
    else:
        print("Peptide not found.")
