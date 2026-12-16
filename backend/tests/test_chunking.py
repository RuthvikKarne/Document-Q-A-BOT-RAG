import unittest

from backend.chunking import chunk_pages


class ChunkPagesTests(unittest.TestCase):
    def test_chunks_overlap_and_keep_source_page(self):
        result = chunk_pages(
            [{"text": "abcdefghijkl", "page_number": 7}],
            chunk_size=6,
            overlap=2,
        )

        self.assertEqual(
            result,
            [
                {"text": "abcdef", "page_number": 7},
                {"text": "efghij", "page_number": 7},
                {"text": "ijkl", "page_number": 7},
            ],
        )

    def test_each_page_starts_a_new_chunk_sequence(self):
        result = chunk_pages(
            [
                {"text": "abcd", "page_number": 1},
                {"text": "efgh", "page_number": 2},
            ],
            chunk_size=3,
            overlap=1,
        )

        self.assertEqual(
            result,
            [
                {"text": "abc", "page_number": 1},
                {"text": "cd", "page_number": 1},
                {"text": "efg", "page_number": 2},
                {"text": "gh", "page_number": 2},
            ],
        )

    def test_empty_and_whitespace_pages_are_skipped(self):
        result = chunk_pages(
            [
                {"text": "", "page_number": 1},
                {"text": "   ", "page_number": 2},
            ]
        )

        self.assertEqual(result, [])

    def test_rejects_non_positive_chunk_size(self):
        for chunk_size in (0, -1):
            with self.subTest(chunk_size=chunk_size):
                with self.assertRaises(ValueError):
                    chunk_pages([], chunk_size=chunk_size)

    def test_rejects_invalid_overlap(self):
        for overlap in (-1, 4):
            with self.subTest(overlap=overlap):
                with self.assertRaises(ValueError):
                    chunk_pages([], chunk_size=4, overlap=overlap)


if __name__ == "__main__":
    unittest.main()
