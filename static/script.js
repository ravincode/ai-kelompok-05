const resultsEl = document.getElementById("results");
const messageEl = document.getElementById("message");

function showMessage(text, error=false){messageEl.textContent=text;messageEl.style.color=error?"#b42318":"";}
function escapeHtml(value){
  return String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}
function renderBooks(books, kind="recommendation"){
  if(!books || books.length===0){resultsEl.innerHTML='<div class="empty">Tidak ada buku yang ditemukan.</div>';return;}
  resultsEl.innerHTML=books.map(book=>`
    <article class="result-card">
      <div class="book-info">
        <div class="book-id">${escapeHtml(book.id_buku)}</div>
        <div class="book-title">${escapeHtml(book.judul)}</div>
        <div class="book-meta">${escapeHtml(book.topik)}${book.level ? " · "+escapeHtml(book.level):""}</div>
        ${book.alasan ? `<div class="reason">${escapeHtml(book.alasan)}</div>`:""}
      </div>
      <div class="book-action">
        ${book.skor !== undefined ? `<div class="score">Skor ${Number(book.skor).toFixed(3).replace(".", ",")}</div>`:""}
        <button class="similar-btn" data-book="${escapeHtml(book.id_buku)}">Cari yang mirip</button>
      </div>
    </article>`).join("");
  messageEl.scrollIntoView({behavior:"smooth", block:"start"});
}
async function getJson(url){
  const response=await fetch(url);
  const data=await response.json();
  if(!response.ok) throw new Error(data.error || "Permintaan tidak berhasil.");
  return data;
}
document.getElementById("recommend-form").addEventListener("submit",async event=>{
  event.preventDefault(); const id=document.getElementById("student-id").value.trim();
  const nonPersonal=document.getElementById("non-personal").checked;
  showMessage("Sedang mengambil rekomendasi..."); resultsEl.innerHTML="";
  try{
    const data=await getJson(`/rekomendasi/${encodeURIComponent(id)}${nonPersonal?"?personal=0":""}`);
    const label=data.mode==="personal"?"Rekomendasi personal":data.mode==="cold_start"?"Mode pengguna baru":"Mode non-personal";
    showMessage(`${label} · ${data.jumlah_hasil} buku · ${data.latensi_ms ?? "-"} ms`);
    renderBooks(data.rekomendasi);
  }catch(error){showMessage(error.message,true);resultsEl.innerHTML='<div class="empty">Periksa kembali ID mahasiswa yang dimasukkan.</div>';}
});
document.getElementById("search-form").addEventListener("submit",async event=>{
  event.preventDefault(); const q=document.getElementById("book-query").value.trim();
  showMessage("Mencari katalog..."); resultsEl.innerHTML="";
  try{const data=await getJson(`/cari?q=${encodeURIComponent(q)}`);showMessage(`${data.jumlah_hasil} buku ditemukan`);renderBooks(data.hasil,"search");}
  catch(error){showMessage(error.message,true);}
});
resultsEl.addEventListener("click",async event=>{
  const button=event.target.closest("[data-book]"); if(!button)return;
  const id=button.dataset.book;showMessage(`Mencari buku yang mirip dengan ${id}...`);
  try{const data=await getJson(`/buku/${encodeURIComponent(id)}/mirip`);showMessage(`Buku yang mirip dengan ${data.judul}`);renderBooks(data.buku_serupa,"similar");}
  catch(error){showMessage(error.message,true);}
});
