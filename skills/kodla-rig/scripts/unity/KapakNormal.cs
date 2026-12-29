using UnityEngine; using UnityEditor; using System.IO; using System.Linq;
/// Assets/Editor'a koy. FBX'in yanindaki ayni adli .json'da "sekiller" varsa o seklin normal farkini yazar (yuz.py sekil_json). Konumlar ve klip egrileri degismez; .json FBX'ten once kopyalanmali.
/// Neden: Unity FBX'teki sekil normalini sifir okuyor, kapali goz kapagi koyu kaliyor.
public class KapakNormal : AssetPostprocessor {
    [System.Serializable] class Sekil { public string ad, ag; public float[] P, N; }
    [System.Serializable] class Dosya { public Sekil[] sekiller; }
    static Vector3 B(float[] p, int i) => new Vector3(-p[3 * i], p[3 * i + 1], p[3 * i + 2]);      // Blender nesne uzayi -> Unity ag uzayi (x aynali)
    void OnPostprocessModel(GameObject go) {
        var y = Path.ChangeExtension(assetPath, ".json"); if (!File.Exists(y)) return; var D = JsonUtility.FromJson<Dosya>(File.ReadAllText(y)); if (D?.sekiller == null || D.sekiller.Length == 0) return; context.DependsOnSourceAsset(y);
        foreach (var r in go.GetComponentsInChildren<SkinnedMeshRenderer>(true)) {
            var S = D.sekiller.Where(s => s.ag == r.name).ToArray(); if (S.Length == 0) continue; var m = r.sharedMesh; int n = m.vertexCount, k = m.blendShapeCount; var V = m.vertices;
            var K = Enumerable.Range(0, k).SelectMany(i => Enumerable.Range(0, m.GetBlendShapeFrameCount(i)).Select(f => { var v = new Vector3[n]; var a = new Vector3[n]; var t = new Vector3[n]; m.GetBlendShapeFrameVertices(i, f, v, a, t); return (ad: m.GetBlendShapeName(i), w: m.GetBlendShapeFrameWeight(i, f), v, a, t); })).ToArray();
            foreach (var s in S) {
                var h = K.Where(x => x.ad == s.ad).ToArray(); if (h.Length == 0) { Debug.LogWarning(assetPath + ": sekil yok " + s.ad); continue; } int sayi = s.P.Length / 3; var bulundu = new bool[sayi];
                for (int i = 0; i < n; i++) { float en = 1e-8f; int j = -1; for (int q = 0; q < sayi; q++) { float u = (B(s.P, q) - V[i]).sqrMagnitude; if (u < en) { en = u; j = q; } } if (j >= 0) { h[^1].a[i] = B(s.N, j); bulundu[j] = true; } }
                int e = bulundu.Count(x => !x); if (e > 0) Debug.LogWarning($"{assetPath}: {s.ad} {e}/{sayi} nokta eslesmedi (FBX ile .json ayni cikistan mi, olcek 1 mi?)");
            }
            m.ClearBlendShapes(); foreach (var x in K) m.AddBlendShapeFrame(x.ad, x.w, x.v, x.a, x.t);
        }
    }
}
