Shader "Skybox/DayGrade"
{
    Properties
    {
        _Zenith ("Zenith", Color) = (0.25, 0.4, 0.75, 1)
        _Horizon ("Horizon", Color) = (0.9, 0.7, 0.5, 1)
        _Ground ("Ground", Color) = (0.3, 0.25, 0.28, 1)
        _SunColor ("Sun", Color) = (1, 0.9, 0.6, 1)
        _SunDir ("Sun Direction", Vector) = (0, 0.3, 1, 0)
        _SunPower ("Sun Power", Float) = 400
        _GlowPower ("Glow Power", Float) = 8
        _Exposure ("Exposure", Float) = 1.1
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

            half4 _Zenith;
            half4 _Horizon;
            half4 _Ground;
            half4 _SunColor;
            float4 _SunDir;
            float _SunPower;
            float _GlowPower;
            float _Exposure;

            struct appdata
            {
                float4 vertex : POSITION;
            };

            struct v2f
            {
                float4 pos : SV_POSITION;
                float3 dir : TEXCOORD0;
            };

            v2f vert(appdata v)
            {
                v2f o;
                o.pos = UnityObjectToClipPos(v.vertex);
                o.dir = v.vertex.xyz;
                return o;
            }

            fixed4 frag(v2f i) : SV_Target
            {
                float3 dir = normalize(i.dir);
                float above = saturate(dir.y);
                float3 col = lerp(_Ground.rgb, _Horizon.rgb, saturate(dir.y * 6.0 + 0.2));
                col = lerp(col, _Zenith.rgb, above * above);
                float3 sun = normalize(_SunDir.xyz);
                float facing = saturate(dot(dir, sun));
                col += _SunColor.rgb * pow(facing, _SunPower);
                col += _SunColor.rgb * pow(facing, _GlowPower) * 0.45;
                return float4(col * _Exposure, 1);
            }
            ENDCG
        }
    }
}
