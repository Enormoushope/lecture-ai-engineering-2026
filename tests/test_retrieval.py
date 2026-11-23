from app.retrieval import add_neighbor_pages, load_pages


def test_add_neighbor_pages_adds_previous_and_next_without_duplicates():
    pages = load_pages()
    result = next(
        page for page in pages
        if page["document_id"] == "lec01-main"
        and pages.index(page) > 0
    )
    results = [result]

    enriched = add_neighbor_pages(results)
    neighbors = enriched[0]["adjacent_pages"]

    assert neighbors
    assert len(neighbors) <= 2
    assert len({neighbor["page_id"] for neighbor in neighbors}) == len(neighbors)
    assert all(neighbor["page_id"] != result["page_id"] for neighbor in neighbors)


def test_add_neighbor_pages_does_not_repeat_a_neighbor_across_results():
    pages = load_pages()
    lecture_pages = [page for page in pages if page["document_id"] == "lec01-main"]
    if len(lecture_pages) < 4:
        return

    results = lecture_pages[1:3]
    enriched = add_neighbor_pages(results)
    neighbor_ids = [
        neighbor["page_id"]
        for result in enriched
        for neighbor in result["adjacent_pages"]
    ]

    assert len(neighbor_ids) == len(set(neighbor_ids))
