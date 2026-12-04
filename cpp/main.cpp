#include <iostream>
#include <cstdint>
std::uint64_t cycles(std::uint64_t payload,std::uint64_t width,std::uint64_t fixed,std::uint64_t header){auto total=payload+header;return fixed+total/width+(total%width!=0);}
int main(){std::cout<<cycles(256,32,5,16)<<" cycles\n";}
