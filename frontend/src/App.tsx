import { useState, useEffect } from "react";
import { assetServices } from "./services/api";
import type { Asset } from "./types/asset";
import { Trash2 } from "lucide-react";


function App() {

  const [assets, setAssets] = useState<Asset[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  const handleDelete = async (id: number) => {

    await assetServices.delete(id);
    setAssets(assets.filter((a) => a.id !== id));

  }

  useEffect(() => {

    const fetchAssets = async () => {
      try {

        const data = await assetServices.getAll();
        setAssets(data);
      } catch (err) {
        setError("Failed to connect to the backend.");
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchAssets();
  }, []);

  return (
    <div className="min-h-screen bg-slate-50 p-8 text-slate-900">
      <div className="max-w-3xl mx-auto">
        <header className="mb-10">
          <h1 className="text-4xl font-extrabold tracking-tight text-slate-900">
            Inventory <span className="text-indigo-600">Manager</span>
          </h1>
          <p className="text-slate-500 text-lg mt-2">Real-time asset tracking system</p>
        </header>
        {loading && (
          <div className="flex justify-center py-10">
            <div className="animate-spin rounded-full h-10 w-10 border-b-2 border-indigo-600"></div>

          </div>
        )}
        {error && (
          <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg mb-6">
            {error}
          </div>
        )}
        {!loading && !error && (
          <div className="space-y-4">
            {assets.length === 0 ? (
              <div className="text-center py-20 bg-white rounded-xl border-2 border-dashed border-slate-200">
                <p className="text-slate-400">No assets found. Go to Swagger and add some!</p>
              </div>
            ) : (
              assets.map((asset) => (
                <div
                  key={asset.id}
                  className="bg-white p-5 rounded-xl shadow-sm border border-slate-200 flex justify-between items-center hover:shadow-md transition-shadow"
                >
                  <div>
                    <h2 className="text-lg font-bold text-slate-800">{asset.name}</h2>
                    <div className="flex gap-3 mt-1">
                      <span className="text-xs font-medium px-2 py-0.5 bg-slate-100 text-slate-600 rounded">
                        {asset.category}
                      </span>
                      <span className="text-xs font-mono text-slate-400">
                        ID: {asset.id}
                      </span>
                    </div>
                  </div>

                  <div className="text-right">

                    <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${asset.is_active
                      ? 'bg-green-100 text-green-800'
                      : 'bg-red-100 text-red-800'
                      }`}>
                      {asset.is_active ? 'Active' : 'Inactive'}
                    </span>
                    <button
                      onClick={() => handleDelete(asset.id)}
                      className="text-red-500 hover:text-red-700 transition"
                    >
                      <Trash2 size={16} />
                    </button>
                    <p className="text-lg font-semibold text-slate-700 mt-1">
                      ${asset.value?.toFixed(2) ?? '0.00'}
                    </p>
                  </div>
                </div>
              ))
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export default App;