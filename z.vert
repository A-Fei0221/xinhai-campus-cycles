#version 330
uniform mat4 clip;
uniform bool flag;
uniform float time;
in vec3 vertex;
in mat4 transform;
void main(){
 vec3 p=(transform*vec4(vertex,1.)).xyz;
 gl_Position=clip*vec4(p,1.);
}
