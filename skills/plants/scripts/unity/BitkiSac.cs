// Unity 6000.6 ile yalniz derlendi, CALISTIRILMADI. Only compiled against Unity 6000.6, NEVER RUN.
// Editor klasorune koy / put in an Editor folder. Menu: Kodla > Bitki CSV yerlestir (place CSV).
// CSV: tur,x,y,z,qx,qy,qz,qw,olcek. 'tur' = Assets/Bitki/ icindeki FBX adi / FBX name in Assets/Bitki/. Malzeme baglamaz / assigns no materials.
using System.Collections.Generic; using System.Globalization; using System.IO; using UnityEditor; using UnityEngine;
static class BitkiSac {
    [MenuItem("Blendwright/Bitki CSV yerlestir")]
    static void Yerlestir() {
        var yol = EditorUtility.OpenFilePanel("noktalar.csv", "", "csv"); if (yol.Length == 0) return;
        var kok = new GameObject("Bitki_Sacma"); Undo.RegisterCreatedObjectUndo(kok, "Bitki CSV");
        var onbellek = new Dictionary<string, GameObject>(); int n = 0;
        foreach (var satir in File.ReadLines(yol)) {
            var c = satir.Split(','); if (c.Length < 9) continue;
            float F(int i) => float.Parse(c[i], CultureInfo.InvariantCulture);
            if (!onbellek.TryGetValue(c[0], out var p)) { p = AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Bitki/" + c[0] + ".fbx"); onbellek[c[0]] = p; if (!p) Debug.LogWarning("FBX yok / missing: " + c[0]); }
            if (!p) continue;
            var g = (GameObject)PrefabUtility.InstantiatePrefab(p, kok.transform);
            g.transform.SetPositionAndRotation(new Vector3(F(1), F(2), F(3)), new Quaternion(F(4), F(5), F(6), F(7))); g.transform.localScale = Vector3.one * F(8); n++;
        }
        Debug.Log("Bitki CSV: " + n);
    }
}
