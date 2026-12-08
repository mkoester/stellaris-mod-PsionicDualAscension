"""Every change this mod makes to a vanilla file, with the reason.

build.py copies each named vanilla file whole and applies these in order. A patch that no
longer matches (a game update moved the text) stops the build: re-read the vanilla block
and adjust the patch, never loosen the matching.
"""

from patch_engine import Patch

PATHS = "common/ascension_perks/00_ascension_paths.txt"
SPECIES_TRAITS = "common/traits/04_species_traits.txt"
ROBOT_TRAITS = "common/traits/05_species_traits_robotic.txt"
LEADER_TRAITS = "common/traits/00_special_leader_traits.txt"
MACHINE_AGE_TRAITS = "common/traits/13_machine_age_traits.txt"
PARAGON_TRAITS = "common/traits/10_paragon_traits.txt"
SCIENTIST_TRAITS = "common/traits/00_scientist_traits.txt"
GOVERNOR_TRAITS = "common/traits/00_governor_traits.txt"
AGENDAS = "common/council_agendas/02_council_agendas_ascensions.txt"
TRAIT_TRIGGERS = "common/scripted_triggers/05_scripted_triggers_traits.txt"
EFFECTS = "common/scripted_effects/00_scripted_effects.txt"
MACHINE_AGE_EFFECTS = "common/scripted_effects/02_machine_age_effects.txt"
ARMIES = "common/armies/01_assault_armies.txt"
ASSIMILATION = "events/assimilation_events.txt"
UTOPIA_EVENTS = "events/utopia_on_action_events.txt"
CITIZENSHIP = "common/species_rights/citizenship_types/00_citizenship_types.txt"


def tradition_category(name: str) -> str:
    return f"common/tradition_categories/01_{name}.txt"


def sub(file, block, old, new, why, count=1):
    return Patch(file, block, old, new, why, count)


def drop(file, block, old, why, count=1):
    return Patch(file, block, old, "", why, count)


def drop_each(file, block, lines, why):
    return [drop(file, block, line, why) for line in lines]


# --- ascension perks --------------------------------------------------------------------

PSIONIC_EXCLUSION = """custom_tooltip = {
    fail_text = "requires_not_ap_mind_over_matter"
    has_psionic_ascension = no
}"""

FORCED_PSIONIC_LOCKS = [
    "has_origin = origin_shroudwalker_apprentice",
    "has_origin = origin_endbringers",
    "is_chosen_empire = no",
    "is_entropy_drinkers_empire = no",
]

WHY_SECOND = "psionic and this path may be held together; second path only once the first tree is done"
WHY_FORCED = "forced-psionic empires may add this path as their second (lore fit: type gates stay)"


def non_psionic_perk(perk, exclusion=PSIONIC_EXCLUSION, locks=()):
    return [
        drop(PATHS, perk, "has_ascension_perk = ap_mind_over_matter", WHY_SECOND),
        sub(PATHS, perk, exclusion, "pda_second_path_after_psionic = yes", WHY_SECOND),
        *drop_each(PATHS, perk, locks, WHY_FORCED),
    ]


INTERDIMENSIONAL_EXCLUSION = """custom_tooltip = {
    fail_text = "requires_not_ap_interdimensional_processing"
    has_psionic_ascension = no
}"""

ASCENSION_PATHS = [
    *non_psionic_perk("ap_engineered_evolution", locks=FORCED_PSIONIC_LOCKS),
    *non_psionic_perk("ap_the_flesh_is_weak", locks=FORCED_PSIONIC_LOCKS),
    *non_psionic_perk(
        "ap_organo_machine_interfacing",
        locks=["is_chosen_empire = no", "is_entropy_drinkers_empire = no"],
    ),
    *non_psionic_perk(
        "ap_organo_machine_interfacing_assimilator",
        exclusion=INTERDIMENSIONAL_EXCLUSION,
        locks=["is_chosen_empire = no", "is_entropy_drinkers_empire = no"],
    ),
    # Synthetic Evolution keeps the forced-psionic locks: turning the whole species into
    # robots breaks their bond with the Shroud (the user's lore cut, 2026-12-05).
    *non_psionic_perk("ap_synthetic_evolution"),
    sub(
        PATHS,
        "ap_synthetic_evolution",
        "pda_second_path_after_psionic = yes",
        "pda_second_path_after_psionic = yes\n\t\tpda_synthetic_after_psionic = yes",
        "robots carry psionics only with Shroud DLC (trait_robot_psionic)",
    ),
    *non_psionic_perk(
        "ap_synthetic_age",
        exclusion=INTERDIMENSIONAL_EXCLUSION,
        locks=["is_chosen_empire = no", "is_entropy_drinkers_empire = no"],
    ),
    # --- Mind over Matter: open to everyone who already holds another path
    sub(
        PATHS,
        "ap_mind_over_matter",
        """custom_tooltip = {
            fail_text = "synthetic_empire_psionic_ascension"
            NOT = { has_trait = trait_mechanical }
        }""",
        """if = {
			limit = { has_shroud_dlc = no }
			custom_tooltip = {
				fail_text = "synthetic_empire_psionic_ascension"
				NOT = { has_trait = trait_mechanical }
			}
		}""",
        "with Shroud DLC a synth-evolved empire goes psionic as Interdimensional Processing",
    ),
    sub(
        PATHS,
        "ap_mind_over_matter",
        """custom_tooltip = {
            fail_text = "requires_not_ap_engineered_evolution"
            NOT = { has_ascension_perk = ap_engineered_evolution }
        }""",
        "pda_psionic_as_second_path = yes",
        WHY_SECOND,
    ),
    *[
        drop(
            PATHS,
            "ap_mind_over_matter",
            f"""custom_tooltip = {{
                fail_text = "{fail}"
                {test}
            }}""",
            WHY_SECOND,
        )
        for fail, test in [
            ("requires_not_ap_the_flesh_is_weak", "NOT = { has_ascension_perk = ap_the_flesh_is_weak }"),
            ("requires_not_ap_synthetic_evolution", "NOT = { has_ascension_perk = ap_synthetic_evolution }"),
            ("requires_not_ap_synthetic_age", "NOT = { has_ascension_perk = ap_synthetic_age }"),
            (
                "requires_not_ap_organo_machine_interfacing",
                """NOR = {
                    has_ascension_perk = ap_organo_machine_interfacing
                    has_ascension_perk = ap_organo_machine_interfacing_assimilator
                }""",
            ),
        ]
    ],
    sub(
        PATHS,
        "ap_mind_over_matter",
        """custom_tooltip = {
                fail_text = "requires_unplugged_decyberized"
                has_country_flag = is_decyberized
            }""",
        """custom_tooltip = {
				fail_text = "pda_requires_unplugged_choice"
				OR = {
					has_country_flag = is_decyberized
					has_country_flag = is_cyberized
				}
			}""",
        "cyberized Unplugged hold the cybernetic path: psionic may follow as the second",
    ),
    *drop_each(
        PATHS,
        "ap_mind_over_matter",
        [
            "has_ascension_perk = ap_engineered_evolution",
            "has_ascension_perk = ap_the_flesh_is_weak",
            "has_ascension_perk = ap_organo_machine_interfacing",
            "has_ascension_perk = ap_organo_machine_interfacing_assimilator",
            "has_ascension_perk = ap_synthetic_evolution",
            "has_ascension_perk = ap_synthetic_age",
        ],
        WHY_SECOND,
    ),
    *drop_each(
        PATHS,
        "ap_mind_over_matter",
        [
            "has_origin = origin_cybernetic_creed",
            "has_origin = origin_synthetic_fertility",
            "has_origin = origin_evolutionary_predators",
            "has_origin = origin_wilderness",
            "has_valid_civic = civic_augmentation_bazaars",
        ],
        "empires locked to one other path get psionic as their second",
    ),
    drop(
        PATHS,
        "ap_mind_over_matter",
        """OR = {
            is_cyborg_empire = no
            AND = {
                has_origin = origin_unplugged
                NOT = { has_country_flag = is_cyberized }
            }
        }""",
        "without Shroud DLC too, cyborgs may add psionics (trait opposites are lifted)",
    ),
]

# --- tradition categories ---------------------------------------------------------------

OTHER_PATHS = [
    "has_cybernetic_ascension = yes",
    "has_genetic_ascension = yes",
    "has_synthetic_ascension = yes",
    "has_purity_ascension = yes",
    "has_cloning_ascension = yes",
    "has_mutation_ascension = yes",
]
WHY_TREE = "the psionic tree and the other path's tree may be held together"

TRADITION_CATEGORIES = [
    *drop_each(tradition_category("psionics"), "tradition_psionics", OTHER_PATHS, WHY_TREE),
    *drop_each(
        tradition_category("psionics_shroud"), "tradition_psionics_shroud", OTHER_PATHS, WHY_TREE
    ),
    *[
        drop(tradition_category(name), f"tradition_{name}", "has_psionic_ascension = yes", WHY_TREE)
        for name in [
            "genetics", "cybernetics", "synthetics", "cloning", "mutation", "purity",
            "modularity", "nanotech", "virtuality",
        ]
    ],
    # Entropy Drinkers are forced psionic; their second path may be any fitting one but
    # Synthetic Evolution (synthetics keeps the check: the lore cut).
    *[
        drop(tradition_category(name), f"tradition_{name}", "is_entropy_drinkers_empire = no", WHY_FORCED)
        for name in ["genetics", "cybernetics", "cloning", "mutation", "purity", "nanotech", "virtuality"]
    ],
]

# --- council agendas --------------------------------------------------------------------

WHY_AGENDA = "an empire with both paths keeps both paths' agendas"

COUNCIL_AGENDAS = [
    *drop_each(AGENDAS, "agenda_mind_over_matter", OTHER_PATHS, WHY_AGENDA),
    *drop_each(AGENDAS, "agenda_psionic_supremacy", OTHER_PATHS, WHY_AGENDA),
    *drop_each(AGENDAS, "agenda_psionic_supremacy_shroud", OTHER_PATHS[:3], WHY_AGENDA),
    *[
        drop(AGENDAS, agenda, "has_psionic_ascension = yes", WHY_AGENDA)
        for agenda in [
            "agenda_engineered_evolution", "agenda_genetic_pursuit", "agenda_cybernetic_advantage",
            "agenda_flesh_is_weak", "agenda_organo_machine_interfacing", "agenda_synthetic_evolution",
            "agenda_synthetic_yield",
        ]
    ],
]

# --- leviathan harvesting ---------------------------------------------------------------

HARVESTING = [
    drop(TRAIT_TRIGGERS, "can_harvest_dna", "has_psionic_ascension = yes",
         "a genetic + psionic empire keeps harvesting DNA"),
    drop(TRAIT_TRIGGERS, "can_harvest_parts", "has_psionic_ascension = yes",
         "a cybernetic/synthetic + psionic empire keeps harvesting parts"),
]

# --- traits -----------------------------------------------------------------------------

WHY_TRAITS = "psionic and cybernetic/synthetic traits co-exist"

LEADER_OPPOSITES_BOTH = """opposites = {
    leader_trait_cyborg
    leader_trait_limited_cyborg
    leader_trait_synthetic
}"""

TRAITS = [
    drop(SPECIES_TRAITS, "trait_psionic", 'opposites = { "trait_cybernetic" }', WHY_TRAITS),
    drop(SPECIES_TRAITS, "trait_latent_psionic", 'opposites = { "trait_cybernetic" }', WHY_TRAITS),
    drop(SPECIES_TRAITS, "trait_cybernetic",
         'opposites = { "trait_latent_psionic" "trait_psionic" }', WHY_TRAITS),
    *[
        drop(ROBOT_TRAITS, t, 'opposites = { "trait_robot_latent_psionic" "trait_robot_psionic" }',
             "virtual (digital) machines may be psionic")
        for t in ["trait_robot_digital_1", "trait_robot_digital_2"]
    ],
    *[
        drop(ROBOT_TRAITS, t, 'opposites = { "trait_robot_digital_1" "trait_robot_digital_2" }',
             "virtual (digital) machines may be psionic")
        for t in ["trait_robot_latent_psionic", "trait_robot_psionic"]
    ],
    *[
        drop(LEADER_TRAITS, t, line, WHY_TRAITS)
        for t in ["leader_trait_cyborg", "leader_trait_synthetic"]
        for line in ["leader_trait_chosen", "leader_trait_psionic"]
    ],
    *[
        drop(LEADER_TRAITS, t, LEADER_OPPOSITES_BOTH, WHY_TRAITS)
        for t in [
            "leader_trait_psionic", "leader_trait_chosen", "leader_trait_composer_chosen",
            "leader_trait_instrument_chosen", "leader_trait_eater_chosen",
            "leader_trait_whisperers_chosen",
        ]
    ],
    drop(LEADER_TRAITS, "leader_trait_cradle_chosen",
         """opposites = {
             leader_trait_cyborg
             leader_trait_synthetic
         }""", WHY_TRAITS),
    *[
        drop(MACHINE_AGE_TRAITS, t,
             """opposites = {
                 leader_trait_psionic
                 leader_trait_chosen
             }""", WHY_TRAITS)
        for t in ["leader_trait_limited_cyborg", "leader_trait_ritualistic_implants_cyborg"]
    ],
    drop(PARAGON_TRAITS, "leader_trait_governor_psionic_communion",
         'opposites = { "leader_trait_cyborg" "leader_trait_synthetic" }', WHY_TRAITS),
    *[
        sub(file, trait,
            """has_cybernetic_ascension = yes
            has_genetic_ascension = yes
            has_synthetic_ascension = yes""",
            """AND = {
						has_psionic_ascension = no
						OR = {
							has_cybernetic_ascension = yes
							has_genetic_ascension = yes
							has_synthetic_ascension = yes
						}
					}""",
            "psionic destiny traits stay available when the empire also holds another path")
        for file, trait in [
            (SCIENTIST_TRAITS, "leader_trait_truth_seeker"),
            (GOVERNOR_TRAITS, "leader_trait_shroud_preacher"),
        ]
    ],
]

# --- conversion effects -----------------------------------------------------------------

WHY_KEEP = "cyberization keeps psionic traits"
REMOVE_PSIONIC = """remove_trait = trait_latent_psionic
remove_trait = trait_psionic"""

EFFECT_PATCHES = [
    drop(EFFECTS, "create_cybernetic_species_mod", REMOVE_PSIONIC, WHY_KEEP),
    drop(MACHINE_AGE_EFFECTS, "create_cyber_species_effect", REMOVE_PSIONIC, WHY_KEEP),
    drop(MACHINE_AGE_EFFECTS, "create_cyber_creed_species_effect", REMOVE_PSIONIC, WHY_KEEP),
    drop(MACHINE_AGE_EFFECTS, "cyberize_leaders_effect", "remove_trait = leader_trait_psionic",
         WHY_KEEP, count=2),
    drop(MACHINE_AGE_EFFECTS, "cyberize_leaders_limited_effect", "remove_trait = leader_trait_psionic",
         WHY_KEEP, count=2),
    # Synths made from a psionic species keep it as the robot variant (Shroud DLC, as vanilla
    # psionic machines). `prev` is the source species here, as in the vanilla switch.
    sub(MACHINE_AGE_EFFECTS, "set_synth_origin_traits_effect",
        "trait_cave_dweller = { prev = { change_species_characteristics = { add_trait = trait_robot_cave_dweller } } }\n\t\t}",
        """trait_cave_dweller = { prev = { change_species_characteristics = { add_trait = trait_robot_cave_dweller } } }
		}
		if = {
			limit = {
				has_shroud_dlc = yes
				has_trait = trait_psionic
			}
			prev = { change_species_characteristics = { add_trait = trait_robot_psionic } }
		}
		else_if = {
			limit = {
				has_shroud_dlc = yes
				has_trait = trait_latent_psionic
			}
			prev = { change_species_characteristics = { add_trait = trait_robot_latent_psionic } }
		}""",
        "psionic pops turned synth stay psionic (the user's choice, 2026-12-05)"),
    # Leaders: psionic adds on top of erudite / cyborg / synthetic instead of competing in
    # one switch.
    drop(EFFECTS, "update_leader_after_modification",
         """trait_psionic = {
             prev = {
                 add_trait = {
                     trait = leader_trait_psionic
                     show_message = no
                 }
             }
         }""",
         "psionic is handled below, outside the switch, so it adds to the other traits"),
    sub(EFFECTS, "update_leader_after_modification",
        """limit = {
            species = {
                has_trait = trait_robot_psionic
            }
        }""",
        """limit = {
				species = {
					OR = {
						has_trait = trait_robot_psionic
						has_trait = trait_psionic
					}
				}
			}""",
        "psionic leader trait for organic and robot psionic species alike"),
    sub(EFFECTS, "update_leader_after_modification",
        """else_if = {
            limit = {
                species = {
                    has_virtual_species_trait = yes
                }
            }""",
        """if = {
			limit = {
				species = {
					has_virtual_species_trait = yes
				}
			}""",
        "a psionic leader still gets virtual / cyborg / synthetic"),
]

# --- jobs, armies, events ---------------------------------------------------------------

OTHER = [
    sub(ARMIES, "psionic_army", "has_trait = trait_shroud_forged",
        "has_trait = trait_shroud_forged\n\t\t\t\thas_trait = trait_robot_psionic",
        "psionic synths (synthetic + psionic) raise psionic armies"),
    drop(UTOPIA_EVENTS, "id:utopia.2509", "has_psionic_species_trait = no",
         "genetic + psionic leaders get erudite too"),
    *[
        drop(ASSIMILATION, f"id:assimilation.{n}", "inline_script = traits/remove_all_psionic_traits",
             "cyborg assimilation keeps psionic traits")
        for n in (200, 210)
    ],
    *[
        drop(ASSIMILATION, f"id:assimilation.{n}",
             """remove_trait = trait_cybernetic
             inline_script = traits/remove_all_cybernetic_traits""",
             "psionic assimilation keeps cybernetic traits")
        for n in (300, 310)
    ],
]

# --- assimilation with both traditions ---------------------------------------------------
# An empire with cyborg and psionic assimilation (pda_dual_assimilator) gives both traits in
# one pass, whichever of the two living standards a species is on. Robots under psionic
# assimilation (Shroud) keep vanilla's pass: they must not turn cyborg.

WHY_GATE = ("vanilla's allow chain stops at the cyborg branch: a cyborg empire with psionic "
            "assimilation may still psi-assimilate a cyborg species")
WHY_DUAL = "an empire with both assimilation traditions gives both traits in one pass"
TRANSFER_END = "TRANSFER = assimilate_pop_group_effect }"
HIVE_TRAIT = {200: "remove_trait", 210: "add_trait", 300: "remove_trait", 310: "add_trait"}


def run_assimilation(type_, traits, species_effect=""):
    return f"""inline_script = {{
				script = assimilation/run
				TYPE = {type_}
				TARGET_SPECIES = create_assimilation_species
				TRAITS = "
					{traits}
				"
				SPECIES_EFFECT = "{species_effect}"
				TRANSFER = assimilate_pop_group_effect
			}}"""


def dual_traits(n):
    return f"""add_trait = trait_cybernetic
					add_trait = trait_psionic
					remove_trait = trait_self_modified
					remove_trait = trait_latent_psionic
					remove_trait = trait_robot_latent_psionic
					{HIVE_TRAIT[n]} = trait_hive_mind"""


def psionic_robot_pass(n):
    """Vanilla's psionic pass (300/310), for the robot pop groups only."""
    return run_assimilation("pda_robot_psionic", f"""add_trait = trait_psionic
					remove_trait = trait_self_modified
					remove_trait = trait_latent_psionic
					remove_trait = trait_robot_latent_psionic
					{HIVE_TRAIT[n]} = trait_hive_mind""", """
					inline_script = {
						script = traits/replace_cyborg_climate_preference
						SOURCE = event_target:old_species
					}
				""")


def dual_branch(n):
    """Wraps the event's vanilla pass in `else`; the `if` gives both traits."""
    vanilla_type = "cyborg" if n < 300 else "psionic"
    if n < 300:
        dual = run_assimilation("cyborg", dual_traits(n))
    else:
        dual = run_assimilation("pda_organic_psionic", dual_traits(n)) + "\n\t\t\t" + psionic_robot_pass(n)
    head = f"inline_script = {{ script = assimilation/run TYPE = {vanilla_type}"
    return [
        # the closing brace first: afterwards the new branch holds the same text
        sub(ASSIMILATION, f"id:assimilation.{n}", TRANSFER_END,
            "TRANSFER = assimilate_pop_group_effect\n\t\t\t}\n\t\t}", WHY_DUAL),
        sub(ASSIMILATION, f"id:assimilation.{n}", head, f"""if = {{
			limit = {{ owner = {{ pda_dual_assimilator = yes }} }}
			{dual}
		}}
		else = {{
			inline_script = {{
				script = assimilation/run
				TYPE = {vanilla_type}""", WHY_DUAL),
    ]


DUAL_ASSIMILATION = [
    sub(CITIZENSHIP, "citizenship_assimilation",
        """fail_text = CYBORG_SPECIES_MUST_BE_ORGANIC
        OR = {""",
        """fail_text = CYBORG_SPECIES_MUST_BE_ORGANIC
				OR = {
					AND = {
						has_trait = trait_cybernetic
						is_psionic_species = no
						is_robotic = no
						from = { pda_psionic_assimilator = yes }
					}""",
        WHY_GATE),
    *[p for n in (200, 210, 300, 310) for p in dual_branch(n)],
]

ALL = [
    *ASCENSION_PATHS,
    *TRADITION_CATEGORIES,
    *COUNCIL_AGENDAS,
    *HARVESTING,
    *TRAITS,
    *EFFECT_PATCHES,
    *OTHER,
    *DUAL_ASSIMILATION,
]

# --- localisation -----------------------------------------------------------------------
# (key, old, new): `old` is replaced inside the vanilla English value, which is copied to
# localisation/english/replace/. Same fail-loud rule as the script patches.

PSI = "['concept_psionic_ascension']"
SECOND_PSI = f", and {PSI} as a second path once its tree is finished."
PSI_FIRST = (
    f"§RWARNING: {PSI} must be the first Ascension Path. Once its tree is finished, one more "
    "Ascension Path that fits the empire may follow (not Synthetic Evolution).§!"
)
PSI_FIRST_OLD = f"§RWARNING: Blocks all Ascension Paths except for {PSI}.§!"

DUAL_NOTE = (
    "\\n\\n§GAn empire with ['tradition:tr_cybernetics_transubstantiation_synthesis'] and "
    "['tradition:tr_psionics_psionic_assimilation'] (or ['tradition:tr_psionics_shroud_great_awakening']) "
    "gives organic species ['trait:trait_cybernetic'] and ['trait:trait_psionic'] in one pass.§!"
)

LOC = [
    ("civic_ap_blockade_tt", PSI_FIRST_OLD, PSI_FIRST),
    ("origin_shroudwalker_apprentice_desc", PSI_FIRST_OLD, PSI_FIRST),
    ("origin_endbringers_desc", PSI_FIRST_OLD, PSI_FIRST),
    *[
        (key, f"except for ['concept_{path}_ascension'].", f"except for ['concept_{path}_ascension']{SECOND_PSI}")
        for key, path in [
            ("origin_cybernetic_creed_desc", "cybernetic"),
            ("civic_augmentation_bazaars_desc", "cybernetic"),
            ("origin_synthetic_fertility_desc", "synthetic"),
            ("origin_wilderness_desc", "purity"),
            ("origin_evolutionary_predators_desc", "mutation"),
        ]
    ],
    ("living_standard_cyborg_assimilation_psionic_tooltip",
     "\\n\\n§RDue to incompatibility with Cybernetic implants, any Psionic traits will be removed.§!",
     "\\n\\n§GPsionic traits are kept.§!"),
    ("living_standard_psi_assimilation_cyborg_tooltip",
     "\\n\\n§RTo achieve purity of spirit and body, all Cybernetic traits will be removed.§!",
     "\\n\\n§GCybernetic traits are kept.§!"),
    # psi_assimilation_cyborg_tooltip includes psi_assimilation_tooltip, so it says it too
    *[(key, old, old + DUAL_NOTE) for key, old in [
        ("living_standard_cyborg_assimilation_tooltip", "$living_standard_tech_assimilation_tooltip$"),
        ("living_standard_cyborg_ego_assimilation_tooltip", "$living_standard_ego_assimilation_tooltip$"),
        ("living_standard_psi_assimilation_tooltip", "This species is awakening to its psionic potential."),
    ]],
]
