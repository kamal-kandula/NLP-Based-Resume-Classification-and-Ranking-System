# Resume Classification and Ranking — NLP Prototype

This repository is an early Python prototype exploring resume text preprocessing, job-category classification, and relevance ranking against a job description.

The current implementation is a set of scripts and notebooks rather than a fully packaged application. The README intentionally describes what is present in the repository, not a larger system that has not been implemented.

## Current implementation

- `preprocessing.py` removes HTML-like tags, punctuation and digits, tokenizes text, removes English stop words, and applies WordNet lemmatization.
- `classification.py` reads a resume dataset, creates TF-IDF features, trains Logistic Regression, Random Forest, linear SVM and XGBoost classifiers, prints classification reports, and saves model artifacts.
- `ranking.py` contains TF-IDF and Sentence-Transformer similarity methods and a hybrid score.
- `app.py` is an early Streamlit interface for uploading text resumes and viewing category/ranking output.
- `EDA.ipynb` and `Model_Training.ipynb` contain exploratory and model-training work.

## Dependencies

Install the packages listed in `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

The preprocessing code uses NLTK data. Download the resources before training:

```python
import nltk
nltk.download("punkt")
nltk.download("stopwords")
nltk.download("wordnet")
nltk.download("omw-1.4")
```

## Data and model artifacts

The training script expects a CSV at `data/Resume_Data.csv` with at least these columns:

- `Resume_Text`: resume text used for feature extraction
- `Category`: target job-role label

The training script writes its fitted vectorizer and classifiers under `models/`. Those generated artifacts and the source dataset are not currently included in this repository. Use data you have permission to process; avoid committing real resumes or other personal information.

## Current limitations

This repository is not yet reproducible from a clean clone:

- The expected training CSV is not included.
- The model artifacts required by the Streamlit app are generated locally and are not included.
- The Streamlit entry point and ranking class need integration cleanup before the end-to-end UI can be considered runnable.
- There is no automated test suite or CI workflow yet.
- The ranking score is a prototype heuristic, not a validated hiring recommendation.

I am keeping this project as an NLP/ML prototype until the missing data contract, artifact generation, application integration, and tests are addressed. It should not be interpreted as a production hiring system.

## License

See the repository license, if applicable.
