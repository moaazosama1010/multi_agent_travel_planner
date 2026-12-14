"""Tests for deterministic project components; no API key is required."""
import tempfile
import unittest
from pathlib import Path
from src.data_loader import load_places, load_sample_guide
from src.retrieval import GuideRetriever, split_into_chunks
from src.reporting import create_markdown_report, save_reports


class FakeEncoder:
    """Small deterministic encoder for unit tests; avoids downloading a model."""
    def encode(self, texts, **kwargs):
        import numpy as np
        vectors = []
        for text in texts:
            lower = text.lower()
            vectors.append([
                float(any(word in lower for word in ("paris", "seine", "museum"))),
                float(any(word in lower for word in ("istanbul", "market", "bosphorus"))),
                float(any(word in lower for word in ("dubai", "desert", "mall"))),
            ])
        return np.asarray(vectors, dtype="float32")


class ProjectTests(unittest.TestCase):
    def test_dataset_has_expected_cities(self):
        places = load_places()
        self.assertTrue({"Istanbul", "Paris", "Dubai"}.issubset(set(places["city"])))

    def test_chunking_returns_content(self):
        chunks = split_into_chunks("Paris has museums. Istanbul has markets.", chunk_size=15)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(chunk.strip() for chunk in chunks))

    def test_retriever_returns_relevant_text(self):
        retriever = GuideRetriever(load_sample_guide(), encoder=FakeEncoder())
        matches = retriever.search("Paris museums and Seine")
        self.assertTrue(matches)

    def test_report_files_are_created(self):
        sample = {
            "destination": "Paris", "budget": 100, "days": 2, "interests": "museums",
            "budget_analysis": {}, "itinerary": {}, "recommendations": {}, "evaluation": {},
        }
        self.assertIn("Travel Plan: Paris", create_markdown_report(sample))
        with tempfile.TemporaryDirectory() as temp_dir:
            md_path, json_path = save_reports(sample, temp_dir)
            self.assertTrue(md_path.exists())
            self.assertTrue(json_path.exists())


if __name__ == "__main__":
    unittest.main()
