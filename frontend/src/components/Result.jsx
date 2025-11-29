// import { useEffect, useState } from "react";
// import { useParams, Link } from "react-router-dom";
// import api from "../config/axios";
// import "./Res.css";

// const vocabularyCategoryMap = {
//   pronouns: "pronouns",
//   verbs: "verbs",
//   adjectives: "adjectives",
//   adverbs: "adverbs",
//   prepositions: "prepositions",
//   "articles-&-determiners": "articles",
//   conjunctions: "conjunctions",
//   interjections: "interjections",
// };

// const functionalCategoryMap = {
//   "daily-life-communication": "daily-life",
//   "travel-&-transportation": "travel",
//   "food-&-dining": "food",
//   "shopping-&-payments": "shopping",
//   "workplace-&-office-communication": "workplace",
//   "education-&-learning": "education",
//   "health-&-emergencies": "health",
//   "social-&-relationship-conversations": "social",
//   "home-&-family-situations": "home",
//   "technology-&-online-communication": "technology",
// };

// export default function Result() {
//   const { language, category } = useParams();
//   const [data, setData] = useState(null);
//   const [loading, setLoading] = useState(true);
//   const [error, setError] = useState(null);

//   useEffect(() => {
//     const fetchData = async () => {
//       setLoading(true);
//       setError(null);
//       try {
//         const categorySlug = category.toLowerCase();
//         let endpoint = "";
//         if (vocabularyCategoryMap[categorySlug]) {
//           endpoint = `/api/vocabulary/${vocabularyCategoryMap[categorySlug]}/`;
//         } else if (functionalCategoryMap[categorySlug]) {
//           endpoint = `/api/functional/${functionalCategoryMap[categorySlug]}/`;
//         } else {
//           throw new Error(`Unknown category: ${category}`);
//         }
//         const response = await api.post(endpoint, { language });
//         setData(response.data);
//       } catch (err) {
//         setError(
//           err.response?.data?.detail || err.message || "Failed to fetch data"
//         );
//       } finally {
//         setLoading(false);
//       }
//     };
//     if (language && category) fetchData();
//   }, [language, category]);

//   const formatLanguageName = (lang) =>
//     lang
//       ? lang
//           .split("-")
//           .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
//           .join(" ")
//       : "";

//   const formatCategoryName = (cat) =>
//     cat
//       ? cat
//           .split("-")
//           .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
//           .join(" ")
//       : "";

//   const renderVocabularyData = () => {
//     if (!data || !data.data) return null;
//     const entries = Object.entries(data.data);
//     return (
//       <div className="vocabulary-grid">
//         {entries.map(([key, value], index) => {
//           const english = value?.english || key;
//           const transliteration = value?.transliteration || "";
//           return (
//             <div key={index} className="vocabulary-card">
//               <div className="voc-pair">
//                 <span className="eng-word">{english}</span>
//                 <span className="arrow">→</span>
//                 <span className="trans-word">{transliteration}</span>
//               </div>
//             </div>
//           );
//         })}
//       </div>
//     );
//   };

//   return (
//     <div className="result-page">
//       <Link to={`/learn/${language}`} className="back-button">
//         <svg
//           viewBox="0 0 24 24"
//           fill="none"
//           stroke="currentColor"
//           strokeWidth="2"
//         >
//           <path d="M19 12H5M12 19l-7-7 7-7" />
//         </svg>
//         <span>Back</span>
//       </Link>

//       <div className="result-page-container">
//         <h1 className="result-page-heading">{formatLanguageName(language)}</h1>

//         <h2 className="result-top-heading">
//           English <span className="top-arrow">→</span> {formatLanguageName(language)}
//         </h2>

//         <h3 className="result-category-heading">{formatCategoryName(category)}</h3>

//         <div className="result-container">
//           {loading && (
//             <div className="result-content">
//               <div className="loading-spinner"></div>
//             </div>
//           )}
//           {error && (
//             <div className="result-content">
//               <div className="error-message">
//                 <p className="error-text">Error: {error}</p>
//               </div>
//             </div>
//           )}
//           {!loading && !error && data && (
//             <div className="result-content">{renderVocabularyData()}</div>
//           )}
//         </div>
//       </div>
//     </div>
//   );
// }

import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import api from "../config/axios";
import "./Res.css";

const vocabularyCategoryMap = {
  pronouns: "pronouns",
  verbs: "verbs",
  adjectives: "adjectives",
  adverbs: "adverbs",
  prepositions: "prepositions",
  "articles-and-determiners": "articles",
  conjunctions: "conjunctions",
  interjections: "interjections",
};

const functionalCategoryMap = {
  "daily-life-communication": "daily-life",
  "travel-and-transportation": "travel",
  "food-and-dining": "food",
  "shopping-and-payments": "shopping",
  "workplace-and-office-communication": "workplace",
  "education-and-learning": "education",
  "health-and-emergencies": "health",
  "social-and-relationship-conversations": "social",
  "home-and-family-situations": "home",
  "technology-and-online-communication": "technology",
};

export default function Result() {
  const { language, category } = useParams();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      setLoading(true);
      setError(null);
      try {
        const categorySlug = category.toLowerCase();
        let endpoint = "";

        if (vocabularyCategoryMap[categorySlug]) {
          endpoint = `/api/vocabulary/${vocabularyCategoryMap[categorySlug]}/`;
        } 
        else if (functionalCategoryMap[categorySlug]) {
          endpoint = `/api/functional/${functionalCategoryMap[categorySlug]}/`;
        } 
        else {
          throw new Error(`Unknown category: ${category}`);
        }

        const response = await api.post(endpoint, { language });
        setData(response.data);

      } catch (err) {
        setError(
          err.response?.data?.detail || err.message || "Failed to fetch data"
        );
      } finally {
        setLoading(false);
      }
    };

    if (language && category) fetchData();
  }, [language, category]);

  const formatLanguageName = (lang) =>
    lang
      ? lang.split("-").map((w) => w.charAt(0).toUpperCase() + w.slice(1)).join(" ")
      : "";

  const formatCategoryName = (cat) =>
    cat
      ? cat.split("-").map((w) => w.charAt(0).toUpperCase() + w.slice(1)).join(" ")
      : "";

  const renderVocabularyData = () => {
    if (!data || !data.data) return null;
    const entries = Object.entries(data.data);

    return (
      <div className="vocabulary-grid">
        {entries.map(([key, value], index) => {
          const english = value?.english || key;
          const transliteration = value?.transliteration || "";
          return (
            <div key={index} className="vocabulary-card">
              <div className="voc-pair">
                <span className="eng-word">{english}</span>
                <span className="arrow">→</span>
                <span className="trans-word">{transliteration}</span>
              </div>
            </div>
          );
        })}
      </div>
    );
  };

  return (
    <div className="result-page">
      <Link to={`/learn/${language}`} className="back-button">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M19 12H5M12 19l-7-7 7-7" />
        </svg>
        <span>Back</span>
      </Link>

      <div className="result-page-container">
        <h1 className="result-page-heading">{formatLanguageName(language)}</h1>
        <h2 className="result-top-heading">
          English <span className="top-arrow">→</span> {formatLanguageName(language)}
        </h2>
        <h3 className="result-category-heading">{formatCategoryName(category)}</h3>

        <div className="result-container">
          {loading && (
            <div className="result-content">
              <div className="loading-spinner"></div>
            </div>
          )}
          {error && (
            <div className="result-content">
              <div className="error-message">
                <p className="error-text">Error: {error}</p>
              </div>
            </div>
          )}
          {!loading && !error && data && (
            <div className="result-content">{renderVocabularyData()}</div>
          )}
        </div>
      </div>
    </div>
  );
}
