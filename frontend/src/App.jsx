import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

const API = "http://127.0.0.1:8000";

function App() {
  const [words, setWords] = useState([]);
  const [dueWords, setDueWords] = useState([]);
  const [history, setHistory] = useState([]);

  const [word, setWord] = useState("");
  const [definition, setDefinition] = useState("");
  const [language, setLanguage] = useState("English");
  const [score, setScore] = useState(5);
  const [message, setMessage] = useState("");

  const loadData = async () => {
    try {
      const all = await axios.get(`${API}/words/`);
      const due = await axios.get(`${API}/words/due/`);
      const reviews = await axios.get(`${API}/words/history/`);

      setWords(all.data);
      setDueWords(due.data);
      setHistory(reviews.data);
    } catch (error) {
      setMessage("Unable to connect to backend.");
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  const addWord = async (e) => {
    e.preventDefault();

    try {
      await axios.post(`${API}/words/`, {
        word,
        definition,
        language,
      });

      setWord("");
      setDefinition("");
      setMessage("Word added successfully!");

      loadData();
    } catch (error) {
      setMessage("Unable to add word.");
    }
  };

  const reviewWord = async (id) => {
    try {
      await axios.post(`${API}/words/${id}/review/`, {
        score: Number(score),
      });

      setMessage("Review completed successfully!");
      loadData();
    } catch (error) {
      setMessage("Unable to review word.");
    }
  };

  const deleteWord = async (id) => {
    try {
      await axios.delete(`${API}/words/${id}`);

      setMessage("Word deleted successfully!");
      loadData();
    } catch (error) {
      setMessage("Unable to delete word.");
    }
  };

  return (
    <div className="container">

      <header>
        <h1>Vocabulary Trainer</h1>
        <p>Learn smarter. Remember longer.</p>
      </header>

      <section className="card">
        <h2>Add New Word</h2>

        <form onSubmit={addWord}>
          <input
            placeholder="Enter a word"
            value={word}
            onChange={(e) => setWord(e.target.value)}
            required
          />

          <input
            placeholder="Enter definition"
            value={definition}
            onChange={(e) => setDefinition(e.target.value)}
            required
          />

          <input
            placeholder="Language"
            value={language}
            onChange={(e) => setLanguage(e.target.value)}
            required
          />

          <button type="submit">Add Word</button>
        </form>
      </section>

      {message && <p className="message">{message}</p>}

      <section className="card">
        <h2>All Vocabulary Words ({words.length})</h2>

        {words.length === 0 ? (
          <p>No vocabulary words added yet.</p>
        ) : (
          words.map((item) => (
            <div className="word" key={item.id}>
              <h3>{item.word}</h3>
              <p>Definition: {item.definition}</p>
              <p>Language: {item.language}</p>
              <p>Easiness Factor: {item.easiness_factor}</p>
              <p>Repetition: {item.repetition}</p>
              <p>Interval: {item.interval} days</p>
              <p>Next Review: {item.next_review}</p>

              <button onClick={() => deleteWord(item.id)}>
                Delete Word
              </button>
            </div>
          ))
        )}
      </section>

      <section className="card">
        <h2>Words Due for Review ({dueWords.length})</h2>

        {dueWords.length === 0 ? (
          <p>No words are currently due for review.</p>
        ) : (
          dueWords.map((item) => (
            <div className="word" key={item.id}>
              <h3>{item.word}</h3>
              <p>{item.definition}</p>

              <label>Review Score: </label>

              <select
                value={score}
                onChange={(e) => setScore(e.target.value)}
              >
                {[0, 1, 2, 3, 4, 5].map((value) => (
                  <option key={value} value={value}>
                    {value}
                  </option>
                ))}
              </select>

              <button onClick={() => reviewWord(item.id)}>
                Submit Review
              </button>
            </div>
          ))
        )}
      </section>

      <section className="card">
        <h2>Review History ({history.length})</h2>

        {history.length === 0 ? (
          <p>No review history available.</p>
        ) : (
          history.map((item) => (
            <div className="word" key={item.id}>
              <p>Word ID: {item.word_id}</p>
              <p>Score: {item.score}</p>
              <p>Easiness Factor: {item.easiness_factor}</p>
              <p>Repetition: {item.repetition}</p>
              <p>Interval: {item.interval} days</p>
            </div>
          ))
        )}
      </section>

    </div>
  );
}

export default App;