using UnityEngine;
using System.Collections.Generic;
using System.Text.RegularExpressions;
/// Ara kemikleri surer: "UpperArmHalf.L", "UpperArm.L" donusunun yarisini alir. Burma kemiklerini surer: "LowerArmTwist1.L", elin yalniz kendi eksenindeki donusunun k/(n+1) kadarini alir.
/// Kapali kapagin isigini surer: "KapakNormal.L" sekli, "LidUp.L" kemiginin kapanma acisiyla 0-100 (kapakAcisi = yuz.py'nin yazdigi 'kapatma acisi ust').
/// Karakterin en ust nesnesine ekle; animasyondan sonra calisir.
[ExecuteAlways, DisallowMultipleComponent]
public class YarimKemik : MonoBehaviour {
    [System.Serializable] struct Cift { public Transform ara, cocuk; public Quaternion durus; }
    [System.Serializable] struct Burma { public Transform kemik, uc; public Quaternion durus, ucDurus; public Vector3 eksen, ucEksen; public float pay; }
    [SerializeField] List<Cift> ciftler = new List<Cift>();
    [SerializeField] List<Burma> burmalar = new List<Burma>();
    [System.Serializable] struct Kapak { public SkinnedMeshRenderer ag; public int sekil; public Transform kemik; public Quaternion durus; }
    [SerializeField] List<Kapak> kapaklar = new List<Kapak>();
    public float kapakAcisi = 40.7f;
    static readonly Regex Tw = new Regex(@"Twist(\d)");
    void Reset() { Kur(); }
    [ContextMenu("Yeniden kur (durus pozunda)")]
    public void Kur() {
        ciftler.Clear(); burmalar.Clear(); kapaklar.Clear(); var hepsi = GetComponentsInChildren<Transform>(true);
        foreach (var r in GetComponentsInChildren<SkinnedMeshRenderer>(true)) for (int i = 0; r.sharedMesh && i < r.sharedMesh.blendShapeCount; i++) {
            var ad = r.sharedMesh.GetBlendShapeName(i); if (!ad.StartsWith("KapakNormal")) continue; var k = System.Array.Find(hepsi, x => x.name == "LidUp" + ad.Substring(11));
            if (k) kapaklar.Add(new Kapak { ag = r, sekil = i, kemik = k, durus = k.localRotation }); else Debug.LogWarning("YarimKemik: kapak kemigi yok " + ad, r);
        }
        foreach (var t in GetComponentsInChildren<Transform>(true)) {
            if (Tw.IsMatch(t.name)) { BurmaEkle(t); continue; }
            if (!t.name.Contains("Half")) continue;
            var c = t.parent.Find(t.name.Replace("Half", ""));
            if (c) ciftler.Add(new Cift { ara = t, cocuk = c, durus = c.localRotation }); else Debug.LogWarning("YarimKemik: esi yok " + t.name, t);
        }
    }
    void BurmaEkle(Transform t) {
        // uc kemik (el): ayni ebeveynin burma olmayan, ara olmayan cocuklarindan uzuv ekseninin en ucundaki
        int n = 0; Transform uc = null;
        foreach (Transform k in t.parent) { if (Tw.IsMatch(k.name)) { n++; continue; } if (!k.name.Contains("Half") && (!uc || k.localPosition.sqrMagnitude > uc.localPosition.sqrMagnitude)) uc = k; }
        if (!uc) { Debug.LogWarning("YarimKemik: burma kemiginin ucu yok " + t.name, t); return; }
        var y = t.parent.TransformDirection(uc.localPosition); burmalar.Add(new Burma { kemik = t, uc = uc, durus = t.localRotation, ucDurus = uc.localRotation, eksen = Eksen(t, y), ucEksen = Eksen(uc, y), pay = int.Parse(Tw.Match(t.name).Groups[1].Value) / (n + 1f) });
    }
    /// Uzuv yonune en yakin yerel eksen (Blender kemiginde Y; baska disa aktariciyla degisebilir)
    static Vector3 Eksen(Transform t, Vector3 y) { var v = t.InverseTransformDirection(y); Vector3 a = new Vector3(Mathf.Abs(v.x), Mathf.Abs(v.y), Mathf.Abs(v.z)); return a.x > a.y && a.x > a.z ? new Vector3(Mathf.Sign(v.x), 0, 0) : a.y > a.z ? new Vector3(0, Mathf.Sign(v.y), 0) : new Vector3(0, 0, Mathf.Sign(v.z)); }
    public int Sayi => ciftler.Count + burmalar.Count;
    void LateUpdate() { Uygula(); }
    public void Uygula() {
        foreach (var c in ciftler) if (c.ara && c.cocuk) c.ara.localRotation = Quaternion.Slerp(c.durus, c.cocuk.localRotation, .5f);
        foreach (var k in kapaklar) if (k.ag && k.kemik) {      // kemigin ucu (Y) Head'e gore ne kadar asagi indi
            Vector3 d = k.durus * Vector3.up, s = k.kemik.localRotation * Vector3.up; k.ag.SetBlendShapeWeight(k.sekil, s.y < d.y ? 100f * Mathf.Clamp01(Vector3.Angle(d, s) / kapakAcisi) : 0f);
        }
        foreach (var b in burmalar) if (b.kemik && b.uc) {
            var q = Quaternion.Inverse(b.ucDurus) * b.uc.localRotation; float d = q.x * b.ucEksen.x + q.y * b.ucEksen.y + q.z * b.ucEksen.z;      // donusun yalniz eksen cevresindeki parcasi
            float a = 2f * Mathf.Rad2Deg * Mathf.Atan2(d, q.w); a = Mathf.DeltaAngle(0, a); b.kemik.localRotation = b.durus * Quaternion.AngleAxis(a * b.pay, b.eksen);
        }
    }
}
