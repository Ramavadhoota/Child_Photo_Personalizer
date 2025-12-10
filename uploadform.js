import { useState } from "react";

export default function UploadForm() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  async function handleUpload(e) {
    e.preventDefault();
    if (!file) return;

    setLoading(true);
    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch("http://127.0.0.1:5001/upload", {
      method: "POST",
      body: formData,
    });

    const data = await res.json();
    setLoading(false);
    setResult(data.output_url);
  }

  return (
    <div style={{ textAlign: "center" }}>
      <h1>Upload Your Photo</h1>

      <form onSubmit={handleUpload}>
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setFile(e.target.files[0])}
        />
        <button type="submit">Upload</button>
      </form>

      {loading && <p>Processing... Please wait.</p>}

      {result && (
        <div style={{ marginTop: "20px" }}>
          <h2>Your Superhero Portrait</h2>
          <img src={result} width="300" />
        </div>
      )}
    </div>
  );
}
