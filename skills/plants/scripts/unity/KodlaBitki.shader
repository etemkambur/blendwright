// Unity 6000.6.10, URP 17.6, Linear renkte bos projede denendi (2026-12-23): hatasiz derlendi. Forward+/Deferred, DOTS ve oynatma kipi denenmedi.
// Kose rengi: R egilme, G kart fazi, B titreme, A karartma. UV0 doku, UV1: x ton, y yukseklik.
// Kabuk malzemesi: _KartFaz ve _Titreme 0, normal map ver, _Cutoff 0. Yaprak malzemesi: _Cutoff 0.5. Cim: _KartFaz 0.8.
Shader "Blendwright/Bitki"
{
    Properties
    {
        [MainTexture] _BaseMap("Atlas ya da kabuk", 2D) = "white" {}
        [Toggle(_NORMALMAP)] _NormalVar("Normal map kullan", Float) = 0
        [NoScaleOffset] _BumpMap("Normal", 2D) = "bump" {}
        _BumpScale("Normal gucu", Float) = 0.8
        _Cutoff("Alfa esigi", Range(0,1)) = 0.5
        _Ton("Renk carpani (dogrusal)", Vector) = (1,1,1,1)
        _Golge("Golge carpani", Vector) = (0.40,0.56,0.68,0)
        _Gun("Gun carpani", Vector) = (1.30,1.22,0.92,0)
        _Parlak("Parlak carpan", Vector) = (1.60,1.42,0.90,0)
        _Arka("Arkadan isik", Range(0,1)) = 0.35
        [Toggle] _KartGolge("Kartlar golge dusursun", Float) = 0
        [Header(Ruzgar)]
        _Yon("Yon (dunya)", Vector) = (1,0,0.3,0)
        _Hiz("Hiz (Hz)", Float) = 0.2
        _Genlik("Genlik (m, ucta)", Float) = 0.2
        _Gecikme("Uc gecikmesi", Float) = 0.15
        _OrnekFaz("Ornek fazi", Float) = 0.5
        _KartFaz("Kart fazi (agacta 0, cimde 0.8)", Float) = 0
        _Esinti("Esinti sikligi (1/m)", Float) = 0.05
        _Titreme("Yaprak titremesi (m)", Float) = 0.015
        _Sonme("Ruzgar sonme uzakligi (m)", Float) = 60
    }
    SubShader
    {
        Tags { "RenderPipeline"="UniversalPipeline" "RenderType"="TransparentCutout" "Queue"="AlphaTest" }
        Cull Off
        HLSLINCLUDE
        #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
        #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Lighting.hlsl"
        #if defined(LOD_FADE_CROSSFADE)
        #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/LODCrossFade.hlsl"
        #endif
        CBUFFER_START(UnityPerMaterial)
            float4 _BaseMap_ST; float4 _Ton, _Golge, _Gun, _Parlak, _Yon;
            float _NormalVar, _BumpScale, _Cutoff, _Arka, _KartGolge, _Hiz, _Genlik, _Gecikme, _OrnekFaz, _KartFaz, _Esinti, _Titreme, _Sonme;
        CBUFFER_END
        TEXTURE2D(_BaseMap); SAMPLER(sampler_BaseMap); TEXTURE2D(_BumpMap); SAMPLER(sampler_BumpMap);
        struct Giris { float4 p : POSITION; float3 n : NORMAL; float4 t : TANGENT; float2 uv : TEXCOORD0; float2 uv2 : TEXCOORD1; float4 r : COLOR; UNITY_VERTEX_INPUT_INSTANCE_ID };
        float3 Ruzgar(float3 p, float4 renk)
        {
            const float TAU = 6.2831853; float3 yer = TransformObjectToWorld(float3(0,0,0)), z = _Time.yyy;
            float ornek = frac(sin(dot(yer, float3(12.9898, 78.233, 37.719))) * 43758.5453);
            float3 yukari = normalize(TransformObjectToWorldDir(float3(0,1,0))), yatay = _Yon.xyz - yukari * dot(_Yon.xyz, yukari); yatay /= max(length(yatay), 1e-3);
            float yol = dot(yer, yatay) * _Esinti - z.x * _Hiz * 0.35, esinti = 0.5 + 0.3 * sin(TAU * yol) + 0.2 * sin(TAU * yol * 2.3 + 1.7);
            float faz = z.x * _Hiz - renk.r * _Gecikme + ornek * _OrnekFaz + renk.g * _KartFaz;          // agacta kart fazi 0: yoksa kart daldan ayrilir
            float son = 1 - smoothstep(_Sonme * 0.6, _Sonme, distance(yer, GetCameraPositionWS()));
            float ana = (0.6 + 0.4 * sin(TAU * faz)) * esinti * _Genlik * renk.r, titre = sin(TAU * (z.x * _Hiz * 6.0 + renk.g * 7.0 + ornek)) * _Titreme * renk.b * esinti;
            float3 ofs = mul((float3x3)GetWorldToObjectMatrix(), (yatay * ana + yukari * titre) * son); float L = length(p); return L > 1e-4 ? normalize(p + ofs) * L : p;
        }
        bool KartMi(float2 uv) { return !(uv.x > 0.75 && uv.y < 0.5) && _Cutoff > 0.01; }                 // palet yuvasi disi = alfa karti
        ENDHLSL
        Pass
        {
            Name "ForwardLit" Tags { "LightMode"="UniversalForward" }
            HLSLPROGRAM
            #pragma target 4.5
            #pragma vertex vert
            #pragma fragment frag
            #pragma shader_feature_local _NORMALMAP
            #pragma multi_compile _ _MAIN_LIGHT_SHADOWS _MAIN_LIGHT_SHADOWS_CASCADE _MAIN_LIGHT_SHADOWS_SCREEN
            #pragma multi_compile_fragment _ _SHADOWS_SOFT _SHADOWS_SOFT_LOW _SHADOWS_SOFT_MEDIUM _SHADOWS_SOFT_HIGH
            #pragma multi_compile_fragment _ _SCREEN_SPACE_OCCLUSION
            #pragma multi_compile_fog
            #pragma multi_compile _ LOD_FADE_CROSSFADE
            #pragma multi_compile_instancing
            #include_with_pragmas "Packages/com.unity.render-pipelines.universal/ShaderLibrary/DOTS.hlsl"
            struct Ara { float4 cs : SV_POSITION; float2 uv : TEXCOORD0; float2 uv2 : TEXCOORD1; float3 ws : TEXCOORD2; float3 n : TEXCOORD3; float4 t : TEXCOORD4; float2 ek : TEXCOORD5; UNITY_VERTEX_INPUT_INSTANCE_ID UNITY_VERTEX_OUTPUT_STEREO };
            Ara vert(Giris i)
            {
                Ara o = (Ara)0; UNITY_SETUP_INSTANCE_ID(i); UNITY_TRANSFER_INSTANCE_ID(i, o); UNITY_INITIALIZE_VERTEX_OUTPUT_STEREO(o);
                o.ws = TransformObjectToWorld(Ruzgar(i.p.xyz, i.r)); o.cs = TransformWorldToHClip(o.ws); o.uv = TRANSFORM_TEX(i.uv, _BaseMap); o.uv2 = i.uv2; o.n = TransformObjectToWorldNormal(i.n); o.t = float4(TransformObjectToWorldDir(i.t.xyz), i.t.w * GetOddNegativeScale()); o.ek = float2(i.r.a, ComputeFogFactor(o.cs.z)); return o;
            }
            half4 frag(Ara i) : SV_Target
            {
                UNITY_SETUP_INSTANCE_ID(i);
                #if defined(LOD_FADE_CROSSFADE)
                LODFadeCrossFade(i.cs);
                #endif
                half4 d = SAMPLE_TEXTURE2D(_BaseMap, sampler_BaseMap, i.uv); clip(d.a - _Cutoff);
                float3 N = normalize(i.n);                                                                 // yuz yonune gore CEVRILMEZ: normal hacimden geliyor
                #if defined(_NORMALMAP)
                half3 nt = UnpackNormalScale(SAMPLE_TEXTURE2D(_BumpMap, sampler_BumpMap, i.uv), _BumpScale); float3 b = cross(N, i.t.xyz) * i.t.w; N = normalize(nt.x * i.t.xyz + nt.y * b + nt.z * N);
                #endif
                Light g = GetMainLight(TransformWorldToShadowCoord(i.ws), i.ws, half4(1,1,1,1)); float ao = i.ek.x;
                #if defined(_SCREEN_SPACE_OCCLUSION)
                ao *= GetScreenSpaceAmbientOcclusion(GetNormalizedScreenSpaceUV(i.cs)).indirectAmbientOcclusion;
                #endif
                float hl = dot(N, g.direction) * 0.5 + 0.5, isik = smoothstep(0.46, 0.64, hl) * smoothstep(0.15, 0.75, g.shadowAttenuation), par = smoothstep(0.78, 0.95, hl) * isik;
                float3 t = lerp(_Golge.rgb, _Gun.rgb, isik); t = lerp(t, _Parlak.rgb, par); t *= lerp(float3(0.42,0.50,0.62), 1, smoothstep(0.15, 0.95, ao));
                float3 c = d.rgb * _Ton.rgb * t * float3(0.84 + 0.32 * i.uv2.x, 0.88 + 0.24 * i.uv2.x, 1) * g.color;
                float3 V = GetWorldSpaceNormalizeViewDir(i.ws); c += d.rgb * pow(saturate(dot(-V, g.direction)), 3) * ao * _Arka * g.color * g.shadowAttenuation;
                return half4(MixFog(c, i.ek.y), 1);
            }
            ENDHLSL
        }
        Pass
        {
            Name "ShadowCaster" Tags { "LightMode"="ShadowCaster" }
            ZWrite On ZTest LEqual ColorMask 0
            HLSLPROGRAM
            #pragma target 4.5
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile_vertex _ _CASTING_PUNCTUAL_LIGHT_SHADOW
            #pragma multi_compile _ LOD_FADE_CROSSFADE
            #pragma multi_compile_instancing
            #include_with_pragmas "Packages/com.unity.render-pipelines.universal/ShaderLibrary/DOTS.hlsl"
            float3 _LightDirection, _LightPosition;
            struct Ara { float4 cs : SV_POSITION; float2 uv : TEXCOORD0; UNITY_VERTEX_INPUT_INSTANCE_ID };
            Ara vert(Giris i)
            {
                Ara o; UNITY_SETUP_INSTANCE_ID(i); UNITY_TRANSFER_INSTANCE_ID(i, o); float3 ws = TransformObjectToWorld(Ruzgar(i.p.xyz, i.r)), n = TransformObjectToWorldNormal(i.n);
                #if _CASTING_PUNCTUAL_LIGHT_SHADOW
                float3 l = normalize(_LightPosition - ws);
                #else
                float3 l = _LightDirection;
                #endif
                o.cs = ApplyShadowClamping(TransformWorldToHClip(ApplyShadowBias(ws, n, l))); o.uv = TRANSFORM_TEX(i.uv, _BaseMap); return o;
            }
            half4 frag(Ara i) : SV_Target
            {
                UNITY_SETUP_INSTANCE_ID(i);
                #if defined(LOD_FADE_CROSSFADE)
                LODFadeCrossFade(i.cs);
                #endif
                if (KartMi(i.uv) && _KartGolge < 0.5) discard;                                             // golgeyi ic hacim dusurur; kartlar birbirini benekler
                clip(SAMPLE_TEXTURE2D(_BaseMap, sampler_BaseMap, i.uv).a - _Cutoff); return 0;
            }
            ENDHLSL
        }
        Pass
        {
            Name "DepthOnly" Tags { "LightMode"="DepthOnly" }
            ZWrite On ColorMask R
            HLSLPROGRAM
            #pragma target 4.5
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile _ LOD_FADE_CROSSFADE
            #pragma multi_compile_instancing
            #include_with_pragmas "Packages/com.unity.render-pipelines.universal/ShaderLibrary/DOTS.hlsl"
            struct Ara { float4 cs : SV_POSITION; float2 uv : TEXCOORD0; UNITY_VERTEX_INPUT_INSTANCE_ID };
            Ara vert(Giris i) { Ara o; UNITY_SETUP_INSTANCE_ID(i); UNITY_TRANSFER_INSTANCE_ID(i, o); o.cs = TransformObjectToHClip(Ruzgar(i.p.xyz, i.r)); o.uv = TRANSFORM_TEX(i.uv, _BaseMap); return o; }
            half4 frag(Ara i) : SV_Target
            {
                UNITY_SETUP_INSTANCE_ID(i);
                #if defined(LOD_FADE_CROSSFADE)
                LODFadeCrossFade(i.cs);
                #endif
                clip(SAMPLE_TEXTURE2D(_BaseMap, sampler_BaseMap, i.uv).a - _Cutoff); return i.cs.z;
            }
            ENDHLSL
        }
        Pass
        {
            Name "DepthNormals" Tags { "LightMode"="DepthNormals" }
            ZWrite On
            HLSLPROGRAM
            #pragma target 4.5
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile _ LOD_FADE_CROSSFADE
            #pragma multi_compile_instancing
            #include_with_pragmas "Packages/com.unity.render-pipelines.universal/ShaderLibrary/DOTS.hlsl"
            struct Ara { float4 cs : SV_POSITION; float2 uv : TEXCOORD0; float3 n : TEXCOORD1; UNITY_VERTEX_INPUT_INSTANCE_ID };
            Ara vert(Giris i) { Ara o; UNITY_SETUP_INSTANCE_ID(i); UNITY_TRANSFER_INSTANCE_ID(i, o); o.cs = TransformObjectToHClip(Ruzgar(i.p.xyz, i.r)); o.uv = TRANSFORM_TEX(i.uv, _BaseMap); o.n = TransformObjectToWorldNormal(i.n); return o; }
            half4 frag(Ara i) : SV_Target
            {
                UNITY_SETUP_INSTANCE_ID(i);
                #if defined(LOD_FADE_CROSSFADE)
                LODFadeCrossFade(i.cs);
                #endif
                clip(SAMPLE_TEXTURE2D(_BaseMap, sampler_BaseMap, i.uv).a - _Cutoff); return half4(NormalizeNormalPerPixel(i.n), 0);
            }
            ENDHLSL
        }
    }
}
