#include <charconv>
#include <iostream>
#include <string>
#include <string_view>
int main(int argc, char** argv) {
    if (argc != 5 || std::string_view(argv[1]) != "--text" || std::string_view(argv[3]) != "--repeat") {
        std::cerr << "usage: text_tool --text TEXT --repeat 1..5\n"; return 2;
    }
    std::string text = argv[2];
    if (text.empty() || text.size() > 4096) { std::cerr << "text must contain 1..4096 bytes\n"; return 2; }
    std::string_view raw(argv[4]); int repeat = 0;
    auto [ptr, ec] = std::from_chars(raw.data(), raw.data() + raw.size(), repeat);
    if (ec != std::errc{} || ptr != raw.data() + raw.size() || repeat < 1 || repeat > 5) {
        std::cerr << "repeat must be an integer from 1 to 5\n"; return 2;
    }
    for (int i=0;i<repeat;i++) std::cout << text << '\n';
    return 0;
}
