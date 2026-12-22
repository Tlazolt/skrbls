#!/usr/bin/env python3
"""Offline tests for harvest.py's parser, using fixtures shaped like real
PubMed XML: one pre-1966 record with no abstract, one modern record with one.

    python3 tests/test_parse.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import harvest  # noqa: E402

FIXTURE = """<?xml version="1.0"?>
<PubmedArticleSet>
 <PubmedArticle>
  <MedlineCitation>
   <PMID Version="1">13445803</PMID>
   <Article>
    <Journal>
     <JournalIssue><PubDate><Year>1957</Year><Season>Jan-Feb</Season></PubDate></JournalIssue>
     <Title>Biokhimiia (Moscow, Russia)</Title>
    </Journal>
    <ArticleTitle>[Studies on homogenicity of albomycin].</ArticleTitle>
    <AuthorList>
     <Author><LastName>BRAZHNIKOVA</LastName><Initials>MG</Initials></Author>
     <Author><LastName>LOMAKINA</LastName><Initials>NN</Initials></Author>
    </AuthorList>
    <Language>rus</Language>
    <PublicationTypeList><PublicationType>Journal Article</PublicationType></PublicationTypeList>
   </Article>
   <MeshHeadingList>
    <MeshHeading><DescriptorName>Anti-Bacterial Agents</DescriptorName></MeshHeading>
    <MeshHeading><DescriptorName>Ferrichrome</DescriptorName></MeshHeading>
   </MeshHeadingList>
  </MedlineCitation>
  <PubmedData><ArticleIdList>
   <ArticleId IdType="pubmed">13445803</ArticleId>
  </ArticleIdList></PubmedData>
 </PubmedArticle>
 <PubmedArticle>
  <MedlineCitation>
   <PMID Version="1">17459767</PMID>
   <Article>
    <Journal>
     <JournalIssue><PubDate><MedlineDate>2007 Oct</MedlineDate></PubDate></JournalIssue>
     <Title>International journal of medical microbiology</Title>
    </Journal>
    <ArticleTitle>Albomycin is an <i>effective</i> antibiotic.</ArticleTitle>
    <Abstract>
     <AbstractText Label="BACKGROUND">Albomycin belongs to the sideromycins.</AbstractText>
     <AbstractText Label="RESULTS">A single dose cleared the infection.</AbstractText>
    </Abstract>
    <AuthorList><Author><LastName>Pramanik</LastName><Initials>A</Initials></Author></AuthorList>
    <Language>eng</Language>
    <PublicationTypeList><PublicationType>Journal Article</PublicationType></PublicationTypeList>
   </Article>
  </MedlineCitation>
  <PubmedData><ArticleIdList>
   <ArticleId IdType="pubmed">17459767</ArticleId>
   <ArticleId IdType="doi">10.1016/j.ijmm.2007.03.002</ArticleId>
  </ArticleIdList></PubmedData>
 </PubmedArticle>
</PubmedArticleSet>
"""

def main():
    recs, malformed = harvest.parse_batch(FIXTURE.encode("utf-8"))
    failures = []

    def check(cond, msg):
        if not cond:
            failures.append(msg)

    check(len(recs) == 2, f"expected 2 records, got {len(recs)}")
    check(malformed == 0, f"expected no malformed records, got {malformed}")

    old, new = recs[0], recs[1]

    # The pre-1966 case: the whole point of the two-mode screen.
    check(old["pmid"] == "13445803", "old pmid wrong")
    check(old["year"] == 1957, f"old year wrong: {old['year']}")
    check(old["has_abstract"] is False, "old record should have no abstract")
    check(old["abstract"] is None, "old abstract should be None")
    check(old["languages"] == ["rus"], f"old language wrong: {old['languages']}")
    check(old["doi"] is None, "old record should have no DOI")
    check("BRAZHNIKOVA MG" in old["authors"], f"old authors wrong: {old['authors']}")
    check("Ferrichrome" in old["mesh"], "old MeSH wrong")
    check(old["url"].endswith("/13445803/"), "old url wrong")

    # The modern case.
    check(new["has_abstract"] is True, "new record should have an abstract")
    check("BACKGROUND:" in new["abstract"], "labelled abstract sections not kept")
    check("single dose" in new["abstract"], "second abstract section missing")
    check(new["doi"] == "10.1016/j.ijmm.2007.03.002", f"doi wrong: {new['doi']}")
    check(new["year"] == 2007, f"MedlineDate year not parsed: {new['year']}")
    # Markup inside a title must flatten, not truncate the title at the tag.
    check(new["title"] == "Albomycin is an effective antibiotic.",
          f"inline markup mishandled: {new['title']!r}")

    # A record with no PMID cannot be indexed and must be counted, not dropped.
    no_pmid = """<?xml version="1.0"?><PubmedArticleSet><PubmedArticle>
     <MedlineCitation><Article><ArticleTitle>No identifier here.</ArticleTitle>
     </Article></MedlineCitation></PubmedArticle></PubmedArticleSet>"""
    got, bad = harvest.parse_batch(no_pmid.encode("utf-8"))
    check(got == [] and bad == 1,
          f"record with no PMID should be counted as malformed, got {got!r}/{bad}")

    # An empty but well-formed set parses to nothing, and is not an error here --
    # harvest() is what refuses to call that a completed batch.
    empty = b'<?xml version="1.0"?><PubmedArticleSet></PubmedArticleSet>'
    got, bad = harvest.parse_batch(empty)
    check(got == [] and bad == 0, f"empty set should parse to nothing, got {got!r}/{bad}")

    # An NCBI error carried inside valid XML must raise, not read as empty.
    err = (b'<?xml version="1.0"?><PubmedArticleSet>'
           b"<ERROR>Unable to obtain query #1</ERROR></PubmedArticleSet>")
    try:
        harvest.parse_batch(err)
        check(False, "an embedded <ERROR> was treated as an empty result set")
    except harvest.HarvestError:
        pass

    if failures:
        print(f"{len(failures)} failure(s):")
        for f in failures:
            print("  -", f)
        return 1
    print(f"{len(recs)} records parsed, all checks passed.")
    print(f"  pre-1966 record: has_abstract={old['has_abstract']}, title-only screening applies")
    return 0


if __name__ == "__main__":
    sys.exit(main())
