#!/usr/bin/env python3
"""Reduce the tag vocabulary to the agree-on short list.

Every existing tag maps to zero or more of these 31 tags. Identity tags are
kept even where only one narrator uses them; topic tags survive only if they
group several interviews. Everything else is dropped and stays findable through
the description search.

  python3 scripts/reduce-tags.py          # report
  python3 scripts/reduce-tags.py --write  # apply
"""

import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META = ROOT / "metadata.json"
WRITE = "--write" in sys.argv

MAP = {
    # identity
    "Gay men": ["Gay men"],
    "Gay Black men": ["Gay men", "Black LGBTQ+ people"],
    "Lesbians": ["Lesbians"],
    "Lesbian feminism": ["Lesbians"],
    "Lesbian relationships": ["Lesbians"],
    "Lesbian families": ["Lesbians", "Family"],
    "Older lesbians": ["Lesbians", "Aging"],
    "Bisexual people": ["Bisexual people"],
    "Bisexuality": ["Bisexual people"],
    "Transgender people": ["Transgender people"],
    "Transgender men": ["Transgender people"],
    "Transgender women": ["Transgender people"],
    "Gender transition": ["Transgender people"],
    "Gender identity": ["Transgender people"],
    "Non-binary people": ["Non-binary people"],
    "Genderqueer": ["Non-binary people"],
    "Queer people": ["Queer people"],
    "Two-Spirit people": ["Two-Spirit people"],
    "Asexual people": ["Asexual people"],
    "Asexuality": ["Asexual people"],
    "Black LGBTQ+ people": ["Black LGBTQ+ people"],
    "Black queer people": ["Black LGBTQ+ people"],
    "Afro-Caribbean LGBTQ+ people": ["Black LGBTQ+ people"],
    "Cape Verdean Americans": ["Black LGBTQ+ people"],
    "Latino/a/x LGBTQ+ people": ["Latino/a/x LGBTQ+ people"],
    "Dominican Americans": ["Latino/a/x LGBTQ+ people"],
    "Puerto Ricans": ["Latino/a/x LGBTQ+ people"],
    "Mexican-American families": ["Latino/a/x LGBTQ+ people", "Family"],
    "Indigenous LGBTQ+ people": ["Indigenous LGBTQ+ people"],
    "Indigenous people": ["Indigenous LGBTQ+ people"],
    "Narragansett Indian Tribe": ["Indigenous LGBTQ+ people"],
    "Taino people": ["Indigenous LGBTQ+ people"],
    "Southeast Asian American youth": ["Asian American LGBTQ+ people"],
    "Autistic people": ["Disabled LGBTQ+ people"],
    "Multiracial people": ["Multiracial people"],
    # experience
    "Coming out": ["Coming out"],
    "Family": ["Family"],
    "Gay parents": ["Family"],
    "Queer parents": ["Family", "Queer people"],
    "Same-sex parents": ["Family"],
    "Same-sex marriage": ["Family"],
    "LGBTQ+ chosen families": ["Family"],
    "Foster home care": ["Family"],
    "Drag": ["Drag"],
    "Drag community": ["Drag"],
    "Drag performance": ["Drag"],
    "Drag queens": ["Drag"],
    "Drag kings": ["Drag"],
    "Pageants": ["Drag"],
    "Male impersonators": ["Drag"],
    "Drag families": ["Drag", "Family"],
    "Drag fathers": ["Drag", "Family"],
    "Gay bars": ["Gay bars"],
    "HIV/AIDS": ["HIV/AIDS"],
    "HIV-positive people": ["HIV/AIDS", "Health"],
    "AIDS activists": ["HIV/AIDS", "Activism"],
    "Social work with HIV-positive people": ["Work", "HIV/AIDS"],
    "Activism": ["Activism"],
    "LGBTQ activism": ["Activism"],
    "Queer activism": ["Activism"],
    "Transgender activism": ["Activism", "Transgender people"],
    "LGBTQ+ activists": ["Activism"],
    "Gay activists": ["Activism"],
    "Civil rights activists": ["Activism"],
    "Political activists": ["Activism"],
    "Latino/a/x activists": ["Activism", "Latino/a/x LGBTQ+ people"],
    "Direct action": ["Activism"],
    "Social justice": ["Activism"],
    "Social justice advocacy": ["Activism"],
    "Social justice in art": ["Activism", "Arts and culture"],
    "Fundraising": ["Activism"],
    "LGBTQ+ rights": ["Activism"],
    "Pride parades": ["Activism"],
    "Dyke marches": ["Activism"],
    "Trans marches": ["Transgender people", "Activism"],
    "Prison abolition": ["Incarceration", "Activism"],
    "Racism": ["Racism"],
    "Police brutality": ["Racism"],
    "Transphobia": ["Transphobia"],
    "Anti-transgender discrimination": ["Transphobia"],
    "Homophobia": ["Homophobia"],
    "Health": ["Health"],
    "LGBTQ+ healthcare": ["Health"],
    "Public health": ["Health"],
    "Substance use disorders": ["Health"],
    "Fertility clinics": ["Health"],
    "Mental health professionals": ["Health", "Work"],
    "Religion": ["Religion"],
    "Jehovah's Witnesses": ["Religion"],
    "Seventh-day Adventists": ["Religion"],
    "Unitarian Universalists": ["Religion"],
    "Unitarian Universalist LGBTQ people": ["Religion"],
    "Metropolitan Community Church": ["Religion"],
    "Sacred spaces": ["Religion"],
    "Arts and culture": ["Arts and culture"],
    "Art museums": ["Arts and culture"],
    "Cartoons": ["Arts and culture"],
    "Children’s books": ["Arts and culture"],
    "Drawing": ["Arts and culture"],
    "Performance art": ["Arts and culture"],
    "Puppetry": ["Arts and culture"],
    "Musicians": ["Arts and culture", "Work"],
    "Queer artists": ["Arts and culture", "Queer people"],
    "Creative ability": ["Arts and culture"],
    "Work": ["Work"],
    "Farmers": ["Work"],
    "Community-supported agriculture": ["Work"],
    "Educators": ["Work", "Education"],
    "Social workers": ["Work"],
    "Social work with youth": ["Work"],
    "Education": ["Education"],
    "Home schooling": ["Education"],
    "Outdoor education": ["Education"],
    "Sex work": ["Sex work"],
    "Incarceration": ["Incarceration"],
    "Gay prisoners": ["Incarceration"],
    "LGBTQ+ prisoners": ["Incarceration"],
    "Transgender prisoners": ["Incarceration", "Transgender people"],
    "Aging": ["Aging"],
    "LGBTQ+ older people": ["Aging"],
    # dropped: places, institutions, concepts, one-offs
    "Baltimore": [],
    "Brown University": [],
    "COVID-19": [],
    "Dinosaurs": [],
    "Horseshoe crabs": [],
    "Intersectionality": [],
    "Providence": [],
    "Rhode Island School of Design": [],
    "South Africa": [],
    "Sociology": [],
    "First-generation people": [],
    "Rural LGBTQ people": [],
    "Bullying": [],
    "Child abuse": [],
    "Communal living": [],
    "Housing cooperatives": [],
    "Legal name change": [],
    "Passing (gender)": [],
    "Gender expression": [],
    "Gender nonconformity": [],
    "Gender nonconforming people": [],
    "Butch-femme relationships": [],
    "Feminism": [],
    "Feminism in music": [],
    "Sexism in music": [],
    "LGBTQ events": [],
    "LGBTQ+ communities": [],
    "Social isolation": [],
    "Stigmatization": [],
    "Harassment": [],
}


def main():
    records = json.loads(META.read_text())
    before = collections.Counter()
    after = collections.Counter()
    unmapped = set()
    changed = 0

    for record in records:
        before.update(record["tags"])
        tags = []
        for tag in record["tags"]:
            if tag not in MAP:
                unmapped.add(tag)
                continue
            for target in MAP[tag]:
                if target not in tags:
                    tags.append(target)
        if tags != record["tags"]:
            changed += 1
            record["tags"] = tags
        after.update(tags)

    print(f"unique {len(before)} -> {len(after)}")
    print(f"usages {sum(before.values())} -> {sum(after.values())}")
    print(f"records changed {changed} / {len(records)}")
    print(f"average tags per record {sum(after.values()) / len(records):.1f}")
    if unmapped:
        print("unmapped tags:", sorted(unmapped))

    if WRITE:
        META.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")
        print("written", META)


if __name__ == "__main__":
    main()
