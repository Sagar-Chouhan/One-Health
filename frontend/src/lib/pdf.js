// Keep the PDF engine out of page and CSV downloads. The browser reuses loaded
// modules for subsequent exports.
export async function loadPdfTools() {
  const [{ jsPDF }, { autoTable }] = await Promise.all([
    import("jspdf"),
    import("jspdf-autotable"),
  ]);
  return { jsPDF, autoTable };
}
