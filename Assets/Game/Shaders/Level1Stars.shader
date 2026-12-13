Shader "Skybox/Level1Stars"
{
    Properties
    {
        _MainTex ("Sky", 2D) = "black" {}
        _Tint ("Tint", Color) = (0.5, 0.5, 0.5, 0.5)
        _Exposure ("Exposure", Float) = 1.5
        _Flicker ("Flicker", Range(0, 0.5)) = 0.16
        _FlickerSpeed ("Flicker Speed", Float) = 0.65
        _StarFlow ("Star Flow", Float) = 0
    }

    SubShader
    {
        Tags { "Queue"="Background" "RenderType"="Background" "PreviewType"="Skybox" }
        Cull Off
        ZWrite Off

        Pass
        {
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"

            sampler2D _MainTex;
            float4 _MainTex_TexelSize;
            half4 _Tint;
            float _Exposure;
            float _Flicker;
            float _FlickerSpeed;
            float _StarFlow;

            struct appdata
            {
                float4 vertex : POSITION;
                float3 texcoord : TEXCOORD0;
            };

            struct v2f
            {
                float4 vertex : SV_POSITION;
                float3 texcoord : TEXCOORD0;
            };

            float2 ToRadialCoords(float3 coords)
            {
                float3 normalizedCoords = normalize(coords);
                float latitude = acos(normalizedCoords.y);
                float longitude = atan2(normalizedCoords.z, normalizedCoords.x);
                float2 sphereCoords = float2(longitude, latitude) * float2(0.5 / UNITY_PI, 1.0 / UNITY_PI);
                return float2(0.5, 1.0) - sphereCoords;
            }

            float Hash(float2 cell)
            {
                cell = frac(cell * float2(123.34, 345.45));
                cell += dot(cell, cell + 34.345);
                return frac(cell.x * cell.y);
            }

            v2f vert(appdata v)
            {
                v2f o;
                o.vertex = UnityObjectToClipPos(v.vertex);
                o.texcoord = v.texcoord;
                return o;
            }

            half4 frag(v2f i) : SV_Target
            {
                float2 uv = ToRadialCoords(i.texcoord);
                uv.x += _StarFlow / 360.0;
                half3 color = tex2D(_MainTex, uv).rgb;
                float peak = max(color.r, max(color.g, color.b));
                float2 cell = floor(uv * _MainTex_TexelSize.zw / 3.0);
                float phase = Hash(cell);
                float rate = Hash(cell + 17.17);
                float wave = sin(_Time.y * _FlickerSpeed * lerp(0.65, 1.35, rate) + phase * 6.28318);
                float gain = lerp(1.0 - _Flicker, 1.0, wave * 0.5 + 0.5);
                color *= lerp(1.0, gain, step(0.02, peak));
                color = color * _Tint.rgb * unity_ColorSpaceDouble.rgb * _Exposure;
                return half4(color, 1);
            }
            ENDCG
        }
    }
}
