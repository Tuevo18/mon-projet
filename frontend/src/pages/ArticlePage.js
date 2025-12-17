import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import axios from "axios";
import { API } from "@/App";
import { ArrowLeft, Calendar, User, Film } from "lucide-react";

const ArticlePage = () => {
  const { slug } = useParams();
  const [article, setArticle] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchArticle();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [slug]);

  const fetchArticle = async () => {
    try {
      const response = await axios.get(`${API}/articles/${slug}`);
      setArticle(response.data);
    } catch (error) {
      console.error("Erreur lors du chargement de l'article:", error);
      setError("Article non trouvé");
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('fr-FR', { 
      year: 'numeric', 
      month: 'long', 
      day: 'numeric' 
    });
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  if (error || !article) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 flex items-center justify-center">
        <div className="text-center">
          <Film className="w-16 h-16 text-slate-300 mx-auto mb-4" />
          <p className="text-slate-600 text-lg mb-4">{error || "Article non trouvé"}</p>
          <Link
            to="/"
            className="inline-flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
          >
            <ArrowLeft className="w-4 h-4" />
            Retour à l'accueil
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-slate-200">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <Link
            to="/"
            className="inline-flex items-center gap-2 text-slate-600 hover:text-blue-600 transition-colors mb-4"
            data-testid="back-to-home-link"
          >
            <ArrowLeft className="w-4 h-4" />
            <span>Retour aux critiques</span>
          </Link>
          <div className="flex items-center gap-3">
            <Film className="w-8 h-8 text-blue-600" />
            <h1 className="text-2xl font-bold text-slate-900">CinéCritique</h1>
          </div>
        </div>
      </header>

      {/* Article Content */}
      <main className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Ad Space - Top */}
        <div className="mb-8 bg-slate-200 rounded-lg p-8 text-center text-slate-500">
          <p className="text-sm font-medium">ESPACE PUBLICITAIRE</p>
          <p className="text-xs mt-1">Bannière 728x90</p>
        </div>

        <article className="bg-white rounded-xl shadow-lg p-8 md:p-12" data-testid="article-content">
          {/* Categories */}
          <div className="flex flex-wrap gap-2 mb-4">
            {article.categories.map((cat, idx) => (
              <span
                key={idx}
                className="px-3 py-1 bg-blue-100 text-blue-700 text-xs font-medium rounded-full"
              >
                {cat}
              </span>
            ))}
          </div>

          {/* Title */}
          <h1 className="text-4xl md:text-5xl font-bold text-slate-900 mb-6 leading-tight">
            {article.titre}
          </h1>

          {/* Meta */}
          <div className="flex items-center gap-6 pb-6 mb-8 border-b border-slate-200">
            <div className="flex items-center gap-2 text-slate-600">
              <User className="w-5 h-5" />
              <span className="font-medium">{article.auteur}</span>
            </div>
            <div className="flex items-center gap-2 text-slate-600">
              <Calendar className="w-5 h-5" />
              <span>{formatDate(article.date_publication)}</span>
            </div>
          </div>

          {/* Featured Image */}
          {article.image_principale && (
            <div className="mb-8 rounded-lg overflow-hidden">
              <img
                src={article.image_principale}
                alt={article.titre}
                className="w-full h-auto"
              />
            </div>
          )}

          {/* Introduction */}
          <div className="prose prose-lg max-w-none mb-8">
            <div className="text-xl text-slate-700 leading-relaxed">
              {article.introduction.split('\n').map((para, idx) => (
                <p key={idx} className="mb-4">{para}</p>
              ))}
            </div>
          </div>

          {/* Ad Space - Mid Article */}
          <div className="my-12 bg-slate-200 rounded-lg p-8 text-center text-slate-500">
            <p className="text-sm font-medium">ESPACE PUBLICITAIRE</p>
            <p className="text-xs mt-1">Rectangle 300x250</p>
          </div>

          {/* Sections */}
          {article.sections.map((section, idx) => (
            <div key={idx} className="mb-10">
              <h2 className="text-2xl md:text-3xl font-bold text-slate-900 mb-4">
                {section.title}
              </h2>
              <div className="prose prose-lg max-w-none">
                <div className="text-slate-700 leading-relaxed">
                  {section.content.split('\n').map((para, paraIdx) => (
                    <p key={paraIdx} className="mb-4">{para}</p>
                  ))}
                </div>
              </div>
            </div>
          ))}

          {/* Ad Space - Before Conclusion */}
          <div className="my-12 bg-slate-200 rounded-lg p-8 text-center text-slate-500">
            <p className="text-sm font-medium">ESPACE PUBLICITAIRE</p>
            <p className="text-xs mt-1">Rectangle 300x250</p>
          </div>

          {/* Conclusion */}
          <div className="mb-8 bg-slate-50 rounded-lg p-8 border-l-4 border-blue-600">
            <h2 className="text-2xl md:text-3xl font-bold text-slate-900 mb-4">Conclusion</h2>
            <div className="prose prose-lg max-w-none">
              <div className="text-slate-700 leading-relaxed">
                {article.conclusion.split('\n').map((para, idx) => (
                  <p key={idx} className="mb-4">{para}</p>
                ))}
              </div>
            </div>
          </div>

          {/* Tags */}
          {article.tags.length > 0 && (
            <div className="mt-8 pt-8 border-t border-slate-200">
              <h3 className="text-sm font-semibold text-slate-600 mb-3">MOTS-CLÉS</h3>
              <div className="flex flex-wrap gap-2">
                {article.tags.map((tag, idx) => (
                  <span
                    key={idx}
                    className="px-3 py-1 bg-slate-100 text-slate-700 text-sm rounded-full"
                  >
                    {tag}
                  </span>
                ))}
              </div>
            </div>
          )}
        </article>

        {/* Ad Space - Bottom */}
        <div className="mt-12 bg-slate-200 rounded-lg p-8 text-center text-slate-500">
          <p className="text-sm font-medium">ESPACE PUBLICITAIRE</p>
          <p className="text-xs mt-1">Bannière 728x90</p>
        </div>

        {/* Back to Home */}
        <div className="mt-8 text-center">
          <Link
            to="/"
            className="inline-flex items-center gap-2 px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors font-medium"
            data-testid="back-to-home-button"
          >
            <ArrowLeft className="w-4 h-4" />
            Voir toutes les critiques
          </Link>
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-slate-200 mt-20">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <p className="text-center text-slate-500 text-sm">
            © 2025 CinéCritique. Tous droits réservés.
          </p>
        </div>
      </footer>
    </div>
  );
};

export default ArticlePage;