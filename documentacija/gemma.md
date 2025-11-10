### Configure Gemma.cpp Hello World Project with CMake (Remote Libgemma)

Source: https://github.com/google/gemma.cpp/blob/main/examples/hello_world/README.md

This command initializes the build configuration for the `gemma.cpp` `hello_world` example using CMake. It sets up the project to fetch `libgemma` from a specified Git commit hash on GitHub.

```sh
cmake -B build
```

--------------------------------

### Configure Gemma.cpp Hello World Project with CMake (Local Build)

Source: https://github.com/google/gemma.cpp/blob/main/examples/hello_world/README.md

Use this CMake command to configure the `gemma.cpp` `hello_world` example to build against a locally available version of `gemma.cpp` instead of fetching it remotely. Ensure the build directory is cleared before changing configurations.

```sh
cmake -B build -DBUILD_MODE=local
```

--------------------------------

### Run Gemma.cpp Hello World with Constrained Decoding

Source: https://github.com/google/gemma.cpp/blob/main/examples/hello_world/README.md

This example demonstrates how to apply constrained decoding by using the `--reject` flag followed by a list of token IDs. The model will avoid generating these specified tokens, useful for controlling output content.

```sh
./hello_world [...] --reject 32338 42360 78107 106837 132832 143859 154230 190205
```

--------------------------------

### Configure Gemma.cpp Project with CMake

Source: https://github.com/google/gemma.cpp/blob/main/examples/simplified_gemma/README.md

This command uses CMake to set up the build configuration for the simplified gemma.cpp example project within a 'build' directory. It's the initial step to prepare the project for compilation.

```sh
cmake -B build
```

--------------------------------

### Build Gemma.cpp Hello World Executable

Source: https://github.com/google/gemma.cpp/blob/main/examples/hello_world/README.md

After configuring with CMake, navigate into the `build` directory and use `make` to compile the `hello_world` executable. The `-j` flag can be used for parallel compilation to speed up the build process.

```sh
cd build
make hello_world
```

--------------------------------

### Install Build Tools for gemma.cpp on Windows

Source: https://github.com/google/gemma.cpp/blob/main/README.md

This command-line snippet uses 'winget' to install CMake and Visual Studio 2022 Build Tools with the optional Clang/LLVM C++ frontend, which are required for building gemma.cpp natively on Windows.

```sh
winget install --id Kitware.CMake
winget install --id Microsoft.VisualStudio.2022.BuildTools --force --override "--passive --wait --add Microsoft.VisualStudio.Workload.VCTools;installRecommended --add Microsoft.VisualStudio.Component.VC.Llvm.Clang --add Microsoft.VisualStudio.Component.VC.Llvm.ClangToolset"
```

--------------------------------

### Run Gemma.cpp Hello World with Model Arguments

Source: https://github.com/google/gemma.cpp/blob/main/examples/hello_world/README.md

Execute the compiled `hello_world` program from within its build directory. This command requires specifying the paths to the tokenizer, compressed weights file, and the model type as arguments for the Gemma model.

```sh
./hello_world --tokenizer tokenizer.spm --compressed_weights 2b-it-sfp.sbs --model 2b-it
```

--------------------------------

### Run Gemma with Specific Configuration

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Example command to run the `gemma` executable with a 2B instruction-tuned model using an 8-bit switched floating point weights file and a specified tokenizer.

```sh
./gemma \
--tokenizer tokenizer.spm \
--weights 2b-it-sfp.sbs --model 2b-it
```

--------------------------------

### Run Simplified Gemma.cpp with Model and Tokenizer Arguments

Source: https://github.com/google/gemma.cpp/blob/main/examples/simplified_gemma/README.md

Execute the compiled 'simplified_gemma' program from the 'build' directory, providing paths to the tokenizer and compressed weights files, along with the model type. This command will run the model and print a hardcoded greeting to the terminal.

```sh
./simplified_gemma --tokenizer tokenizer.spm --compressed_weights 2b-it-sfp.sbs --model 2b-it
```

--------------------------------

### Configure Gemma.cpp for Local Build with CMake

Source: https://github.com/google/gemma.cpp/blob/main/examples/simplified_gemma/README.md

Use this CMake command to configure the project to build against a local version of the gemma.cpp library, rather than fetching it from a remote Git commit. Ensure the build directory is cleared before changing configurations.

```sh
cmake -B build -DBUILD_MODE=local
```

--------------------------------

### PaliGemma Interactive Session Example

Source: https://github.com/google/gemma.cpp/blob/main/README.md

An example of an interactive session with the PaliGemma model, demonstrating how to query the model about an image and receive descriptive responses.

```text
> Describe the image briefly
A large building with two towers in the middle of a city.
> What type of building is it?
church
> What color is the church?
gray
> caption image
A large building with two towers stands tall on the water's edge. The building
has a brown roof and a window on the side. A tree stands in front of the
building, and a flag waves proudly from its top. The water is calm and blue,
reflecting the sky above. A bridge crosses the water, and a red and white boat
rests on its surface. The building has a window on the side, and a flag on top.
A tall tree stands in front of the building, and a window on the building is
visible from the water. The water is green, and the sky is blue.
```

--------------------------------

### Build Simplified Gemma.cpp Executable with Make

Source: https://github.com/google/gemma.cpp/blob/main/examples/simplified_gemma/README.md

After configuring with CMake, navigate into the 'build' directory and use 'make' to compile the 'simplified_gemma' executable. The '-j' flag can be added to 'make' for parallel compilation, speeding up the build process.

```sh
cd build
make simplified_gemma
```

--------------------------------

### Define and Install Gemma C++ Executable Targets

Source: https://github.com/google/gemma.cpp/blob/main/CMakeLists.txt

This section configures and defines various executable targets for the gemma.cpp project, including the main 'gemma' application, 'single_benchmark', 'benchmarks', and 'debug_prompt'. Each executable is linked against the 'libgemma' library and other required dependencies such as 'hwy', 'hwy_contrib', 'nlohmann_json', and 'benchmark', ensuring all necessary components are available at runtime. It also specifies the installation path for the executables.

```CMake
# Executable Target

add_executable(gemma gemma/run.cc)
target_link_libraries(gemma libgemma hwy hwy_contrib)
install(TARGETS gemma DESTINATION bin)

add_executable(single_benchmark evals/benchmark.cc)
target_link_libraries(single_benchmark libgemma hwy hwy_contrib nlohmann_json::nlohmann_json)

add_executable(benchmarks evals/benchmarks.cc)
target_link_libraries(benchmarks libgemma hwy hwy_contrib nlohmann_json::nlohmann_json benchmark)

add_executable(debug_prompt evals/debug_prompt.cc)
target_link_libraries(debug_prompt libgemma hwy hwy_contrib nlohmann_json::nlohmann_json)
```

--------------------------------

### Creating a Command Line Alias for gemma.cpp

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Demonstrates how to create a shell alias for the gemma executable, pre-configuring paths and model arguments for easier command-line usage. Users should replace the example paths with their actual model and tokenizer locations.

```sh
alias gemma2b="~/gemma.cpp/build/gemma -- --tokenizer ~/gemma.cpp/build/tokenizer.spm --weights ~/gemma.cpp/build/gemma2-2b-it-sfp.sbs --model gemma2-2b-it --verbosity 0"
```

--------------------------------

### Run Simplified Gemma.cpp with Constrained Decoding (Reject Tokens)

Source: https://github.com/google/gemma.cpp/blob/main/examples/simplified_gemma/README.md

To demonstrate constrained decoding, append the '--reject' flag followed by a space-separated list of token IDs to the execution command. This feature prevents the model from generating specific tokens, such as variations of the word "greeting", ensuring the '--reject' flag is the last argument.

```sh
./simplified_gemma [...] --reject 32338 42360 78107 106837 132832 143859 154230 190205
```

--------------------------------

### Prompting gemma.cpp with Piped Input

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Provides an example of piping truncated file content as input to gemma.cpp using a previously defined alias, illustrating how to feed external data to the model. It's noted that CLI usage is experimental and subject to context length limitations.

```sh
cat configs.h | tail -n 35 | tr '\n' ' ' | xargs -0 echo "What does this C++ code do: " | gemma2b
```

--------------------------------

### Configure and Build the Gemma C++ Library Target

Source: https://github.com/google/gemma.cpp/blob/main/CMakeLists.txt

This snippet defines the 'libgemma' static library target using the previously listed source files. It sets the C++ standard to 17, ensures position-independent code, specifies public include directories, and links necessary external libraries like 'hwy', 'hwy_contrib', and 'sentencepiece-static'. It also includes platform-specific compile definitions and options for Windows to suppress certain warnings and defines the installation path for the library.

```CMake
if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE "Release")
endif()

FetchContent_GetProperties(sentencepiece)

## Library Target

add_library(libgemma ${SOURCES})
set_property(TARGET libgemma PROPERTY CXX_STANDARD 17)
set_target_properties(libgemma PROPERTIES PREFIX "")
set_property(TARGET libgemma PROPERTY POSITION_INDEPENDENT_CODE ON)
target_include_directories(libgemma PUBLIC ./)
target_link_libraries(libgemma hwy hwy_contrib sentencepiece-static)
target_include_directories(libgemma PUBLIC ${sentencepiece_SOURCE_DIR})
target_compile_definitions(libgemma PRIVATE $<$<PLATFORM_ID:Windows>:_CRT_SECURE_NO_WARNINGS NOMINMAX>)
target_compile_options(libgemma PRIVATE $<$<PLATFORM_ID:Windows>:-Wno-deprecated-declarations>)
install(TARGETS libgemma DESTINATION lib)
```

--------------------------------

### Convert Fine-tuned Safetensors Model to .sbs Compressed Format

Source: https://github.com/google/gemma.cpp/blob/main/README.md

This snippet demonstrates how to convert a fine-tuned PaliGemma model from safetensors format to a `.sbs` compressed model file using a bazel build of the compression library. It assumes a locally installed Python environment with torch, numpy, safetensors, and absl-py.

```sh
bazel build //compression/python:compression
BAZEL_OUTPUT_DIR="${PWD}/bazel-bin/compression"
python3 -c "import site; print(site.getsitepackages())"
# Use your sites-packages file here:
ln -s $BAZEL_OUTPUT_DIR [...]/site-packages/compression
python3 python/convert_from_safetensors.py --load_path [...].safetensors.index.json
```

--------------------------------

### Define Executable and Link Libraries for Hello World

Source: https://github.com/google/gemma.cpp/blob/main/examples/hello_world/CMakeLists.txt

This snippet defines the 'hello_world' executable, links it against necessary libraries (hwy, sentencepiece, libgemma), and configures include directories and platform-specific compile definitions and options for Windows.

```CMake
if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE "Release")
endif()

add_executable(hello_world run.cc)
target_link_libraries(hello_world hwy hwy_contrib sentencepiece libgemma)
FetchContent_GetProperties(sentencepiece)
target_include_directories(hello_world PRIVATE ${sentencepiece_SOURCE_DIR})
target_compile_definitions(hello_world PRIVATE $<$<PLATFORM_ID:Windows>:_CRT_SECURE_NO_WARNINGS NOMINMAX>)
target_compile_options(hello_world PRIVATE $<$<PLATFORM_ID:Windows>:-Wno-deprecated-declarations>)
```

--------------------------------

### Download Gemma Model Weights Programmatically from Hugging Face

Source: https://github.com/google/gemma.cpp/blob/main/README.md

This command sequence logs into Hugging Face CLI and then downloads the specified Gemma model (e.g., `gemma-2b-sfp-cpp`) to a local directory. This is an alternative to manual download from the Hugging Face Hub.

```bash
huggingface-cli login
huggingface-cli download google/gemma-2b-sfp-cpp --local-dir build/
```

--------------------------------

### Initialize CMake Build for gemma.cpp Library

Source: https://github.com/google/gemma.cpp/blob/main/README.md

This command initializes the CMake build system, creating a 'build' directory to prepare for compiling gemma.cpp as a library. It sets up the necessary build files and configurations.

```sh
cmake -B build
```

--------------------------------

### Integrating gemma.cpp and Dependencies with CMake FetchContent

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Shows how to use CMake's FetchContent module to pull in gemma.cpp and its dependencies (sentencepiece, highway) directly from their Git repositories, simplifying library inclusion in a project. Users can replace 'origin/main' with a specific commit hash to pin the library version.

```CMake
include(FetchContent)

FetchContent_Declare(sentencepiece GIT_REPOSITORY https://github.com/google/sentencepiece GIT_TAG 53de76561cfc149d3c01037f0595669ad32a5e7c)
FetchContent_MakeAvailable(sentencepiece)

FetchContent_Declare(gemma GIT_REPOSITORY https://github.com/google/gemma.cpp GIT_TAG origin/main)
FetchContent_MakeAvailable(gemma)

FetchContent_Declare(highway GIT_REPOSITORY https://github.com/google/highway.git GIT_TAG da250571a45826b21eebbddc1e50d0c1137dee5f)
FetchContent_MakeAvailable(highway)
```

--------------------------------

### Initialize CMake Project for simplified_gemma

Source: https://github.com/google/gemma.cpp/blob/main/examples/simplified_gemma/CMakeLists.txt

Sets the minimum CMake version, defines the project name, and ensures C++ standard requirements are met for the simplified_gemma application.

```CMake
cmake_minimum_required(VERSION 3.11)
project(simplified_gemma)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
```

--------------------------------

### Initialize CMake Project and Set C++ Standard

Source: https://github.com/google/gemma.cpp/blob/main/examples/hello_world/CMakeLists.txt

This snippet sets the minimum required CMake version, defines the project name, and ensures that C++ standard requirements are enforced for the project.

```CMake
cmake_minimum_required(VERSION 3.11)
project(hello_world)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
```

--------------------------------

### Gemma Command Line Arguments Reference

Source: https://github.com/google/gemma.cpp/blob/main/README.md

This section details the required arguments for the `gemma` executable, including model type, weights file, weight type, and tokenizer file. It serves as a reference for configuring the `gemma` application.

```APIDOC
gemma has the following required arguments:
Argument        | Description                  | Example value
--------------- | ---------------------------- | -----------------------
`--model`       | The model type.              | `2b-it` ... (see below)
`--weights`     | The compressed weights file. | `2b-it-sfp.sbs`
`--weight_type` | The compressed weight type.  | `sfp`
`--tokenizer`   | The tokenizer file.          | `tokenizer.spm`

gemma is invoked as:
./gemma \
--tokenizer [tokenizer file] \
--weights [compressed weights file] \
--weight_type [f32 or bf16 or sfp (default:sfp)] \
--model [2b-it or 2b-pt or 7b-it or 7b-pt or ...]
```

--------------------------------

### Run Gemma with Single-file Weights

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Command to run the `gemma` executable using the newly migrated single-file weights, simplifying the invocation by embedding tokenizer and model type directly within the weights file.

```sh
./gemma --weights .../gemma2-2b-it-sfp-single.sbs
```

--------------------------------

### Build Gemma.cpp on Unix-like Platforms using CMake

Source: https://github.com/google/gemma.cpp/blob/main/README.md

These commands configure and build the gemma.cpp project on Unix-like systems using CMake. The first command initializes the build directory, and the subsequent commands compile the project using the 'make' preset, optionally specifying the number of parallel threads for faster compilation.

```bash
cmake -B build
```

```bash
cmake --preset make
cmake --build --preset make -j [number of parallel threads to use]
```

--------------------------------

### Configure Build Type and Link simplified_gemma Executable

Source: https://github.com/google/gemma.cpp/blob/main/examples/simplified_gemma/CMakeLists.txt

Ensures the build type is set to 'Release' if not specified. Defines the `simplified_gemma` executable, links it against required libraries (Highway, SentencePiece, libgemma), and configures include directories and compile options, including Windows-specific settings.

```CMake
if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE "Release")
endif()

add_executable(simplified_gemma run.cc)
target_link_libraries(simplified_gemma hwy hwy_contrib sentencepiece libgemma)
FetchContent_GetProperties(sentencepiece)
target_include_directories(simplified_gemma PRIVATE ${sentencepiece_SOURCE_DIR})
target_compile_definitions(simplified_gemma PRIVATE $<$<PLATFORM_ID:Windows>:_CRT_SECURE_NO_WARNINGS NOMINMAX>)
target_compile_options(simplified_gemma PRIVATE $<$<PLATFORM_ID:Windows>:-Wno-deprecated-declarations>)
```

--------------------------------

### Build Gemma.cpp using Bazel

Source: https://github.com/google/gemma.cpp/blob/main/README.md

This Bazel command compiles the gemma.cpp project with optimizations enabled (`-c opt`) and specifies C++20 standard compliance. It builds the `gemma` executable, which will be located in the `bazel-bin/` directory upon successful completion.

```bazel
bazel build -c opt --cxxopt=-std=c++20 :gemma
```

--------------------------------

### Compressing Weights to .sbs Format with Bazel

Source: https://github.com/google/gemma.cpp/blob/main/DEVELOPERS.md

After converting PyTorch checkpoints to uncompressed weights, use the `compress_weights.cc` utility via Bazel to generate the final .sbs binary blob. This command requires specifying the path to the uncompressed weights and the desired output filename for the compressed .sbs file.

```Shell
bazel run compression:compress_weights -- --weights=<path/to/uncompressed_weights> --compressed_weights=<path/to/output.sbs>
```

--------------------------------

### Conditionally Fetch gemma.cpp Library

Source: https://github.com/google/gemma.cpp/blob/main/examples/simplified_gemma/CMakeLists.txt

Configures how the gemma.cpp library is fetched based on the BUILD_MODE option. If 'local', it uses a relative path; otherwise, it fetches from the remote Git repository at a specific tag. Defaults to 'remote' if BUILD_MODE is not set.

```CMake
option(BUILD_MODE "'local' or 'remote' git fetch for builds")
if (NOT BUILD_MODE)
  set(BUILD_MODE "remote")
endif()
if (BUILD_MODE STREQUAL "local")
  # Relative path to gemma.cpp from examples/simplified_gemma/build/
  FetchContent_Declare(gemma SOURCE_DIR ../../..) 
else()
  FetchContent_Declare(gemma GIT_REPOSITORY https://github.com/google/gemma.cpp.git GIT_TAG a9aa63fd2ea6b786ed0706d619588bfe2d43370e)
endif()
FetchContent_MakeAvailable(gemma)
```

--------------------------------

### Declare and Fetch External C++ Dependencies with CMake FetchContent

Source: https://github.com/google/gemma.cpp/blob/main/CMakeLists.txt

Demonstrates the use of CMake's 'FetchContent' module to declare and make available external Git repositories required by the gemma.cpp project. This includes 'highway' for SIMD operations, 'sentencepiece' for tokenization, 'nlohmann/json' for JSON parsing, and 'google/benchmark' for performance testing. Specific Git commit tags are used to ensure reproducible builds. Notes on 'absl' dependency for 'sentencepiece' are also included.

```CMake
FetchContent_Declare(highway GIT_REPOSITORY https://github.com/google/highway.git GIT_TAG c5bebf84ad01edec97e336f5c97ca4e0df6b4d06 EXCLUDE_FROM_ALL)
FetchContent_MakeAvailable(highway)

## Note: absl needs to be installed by sentencepiece. This will only happen if
## cmake is invoked with -DSPM_ENABLE_SHARED=OFF and -DSPM_ABSL_PROVIDER=module
FetchContent_Declare(sentencepiece GIT_REPOSITORY https://github.com/google/sentencepiece GIT_TAG 53de76561cfc149d3c01037f0595669ad32a5e7c EXCLUDE_FROM_ALL)
FetchContent_MakeAvailable(sentencepiece)

FetchContent_Declare(json GIT_REPOSITORY https://github.com/nlohmann/json.git GIT_TAG 9cca280a4d0ccf0c08f47a99aa71d1b0e52f8d03 EXCLUDE_FROM_ALL)
FetchContent_MakeAvailable(json)

set(BENCHMARK_ENABLE_TESTING OFF)
set(BENCHMARK_ENABLE_GTEST_TESTS OFF)

FetchContent_Declare(benchmark GIT_REPOSITORY https://github.com/google/benchmark.git GIT_TAG v1.8.2 EXCLUDE_FROM_ALL)
FetchContent_MakeAvailable(benchmark)
```

--------------------------------

### Declare and Fetch External Dependencies (Highway, SentencePiece)

Source: https://github.com/google/gemma.cpp/blob/main/examples/simplified_gemma/CMakeLists.txt

Uses FetchContent to declare and make available the Highway and SentencePiece libraries from their respective Git repositories at specific tags. These are essential for the simplified_gemma project.

```CMake
include(FetchContent)
FetchContent_Declare(highway GIT_REPOSITORY https://github.com/google/highway.git GIT_TAG c5bebf84ad01edec97e336f5c97ca4e0df6b4d06)
FetchContent_MakeAvailable(highway)
FetchContent_Declare(sentencepiece GIT_REPOSITORY https://github.com/google/sentencepiece GIT_TAG 53de76561cfc149d3c01037f0595669ad32a5e7c)
FetchContent_MakeAvailable(sentencepiece)
```

--------------------------------

### Run PaliGemma Vision-Language Model

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Command to run the PaliGemma Vision-Language Model, including specifying the tokenizer, model type, weights, and an image file. Note that image reading currently only supports binary PPMs (P6).

```sh
./gemma \
--tokenizer paligemma_tokenizer.model \
--model paligemma-224 \
--weights paligemma-3b-mix-224-sfp.sbs \
--image_file paligemma/testdata/image.ppm
```

--------------------------------

### Gemma Tokenizer Methods

Source: https://github.com/google/gemma.cpp/blob/main/DEVELOPERS.md

The `Gemma` object provides access to a `Tokenizer` object, which handles the conversion between human-readable strings and numerical token IDs. Key methods include `Encode()` for converting prompts to token vectors and `Decode()` for converting model outputs back to strings. Wrapper functions are available in `benchmark_helper.h` for ease of use.

```APIDOC
Tokenizer:
  Encode(prompt: string) -> token_id_vector: Converts a string prompt into a vector of token IDs.
  Decode(token_id_vector: token_id_vector) -> string: Converts a vector of token IDs back into a string.
```

--------------------------------

### Low-Level Operations with ops.h

Source: https://github.com/google/gemma.cpp/blob/main/DEVELOPERS.md

For advanced users defining new neural network architectures or modifying the inference path of the Gemma model, the `ops.h` header provides direct access to low-level operations. This allows for fine-grained control over the neural network computations.

```APIDOC
ops.h
  Description: Header file providing direct access to low-level neural network operations.
  Usage: Intended for modifying existing architectures or defining new ones within the gemma.cpp framework.
```

--------------------------------

### Build Utility Tools in CMake for gemma.cpp

Source: https://github.com/google/gemma.cpp/blob/main/CMakeLists.txt

This CMake snippet defines two utility executables: `compress_weights` and `migrate_weights`. Both tools are linked against the core `libgemma` library, along with `hwy` and `hwy_contrib` for hardware-accelerated operations.

```CMake
add_executable(compress_weights compression/compress_weights.cc)
target_link_libraries(compress_weights libgemma hwy hwy_contrib)

add_executable(migrate_weights compression/migrate_weights.cc)
target_link_libraries(migrate_weights libgemma hwy hwy_contrib)
```

--------------------------------

### Run RecurrentGemma Model

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Command to run the RecurrentGemma model, which is optimized for longer sequences and has a smaller memory footprint. Requires downloading specific weights and tokenizer files.

```sh
./gemma --tokenizer tokenizer.spm --model gr2b-it --weights 2b-it-sfp.sbs
```

--------------------------------

### Declare and Fetch External Dependencies (Highway, SentencePiece)

Source: https://github.com/google/gemma.cpp/blob/main/examples/hello_world/CMakeLists.txt

This section uses CMake's FetchContent module to declare and make available external Git repositories for 'highway' and 'sentencepiece', specifying their respective Git tags for version control.

```CMake
include(FetchContent)
FetchContent_Declare(highway GIT_REPOSITORY https://github.com/google/highway.git GIT_TAG c5bebf84ad01edec97e336f5c97ca4e0df6b4d06)
FetchContent_MakeAvailable(highway)
FetchContent_Declare(sentencepiece GIT_REPOSITORY https://github.com/google/sentencepiece GIT_TAG 53de76561cfc149d3c01037f0595669ad32a5e7c)
FetchContent_MakeAvailable(sentencepiece)
```

--------------------------------

### Configure and Enable Tests in CMake for gemma.cpp

Source: https://github.com/google/gemma.cpp/blob/main/CMakeLists.txt

This CMake snippet demonstrates how to conditionally enable testing, include GoogleTest, define a list of test source files, and then iterate through them to create individual test executables. It sets specific compile options (`-DHWY_IS_TEST=1`), links necessary libraries (libgemma, GTest::Main, hwy, hwy_contrib, hwy_test), and uses `gtest_discover_tests` to integrate them into the CTest framework. It also includes a separate executable for batch benchmarking.

```CMake
set(GEMMA_ENABLE_TESTS OFF CACHE BOOL "Enable Gemma tests")
if (GEMMA_ENABLE_TESTS)

enable_testing()
include(GoogleTest)

set(GEMMA_TEST_FILES
  backprop/backward_scalar_test.cc
  backprop/backward_test.cc
  backprop/optimize_test.cc
  compression/blob_store_test.cc
  compression/compress_test.cc
  compression/distortion_test.cc
  compression/fields_test.cc
  compression/nuq_test.cc
  compression/sfp_test.cc
  evals/gemma_test.cc
  gemma/tensor_index_test.cc
  ops/bench_matmul.cc
  ops/dot_test.cc
  ops/gemma_matvec_test.cc
  ops/matmul_test.cc
  ops/ops_test.cc
  paligemma/image_test.cc
  paligemma/paligemma_test.cc
  util/threading_test.cc
)

foreach (TESTFILE IN LISTS GEMMA_TEST_FILES)
  # The TESTNAME is the name without the extension or directory.
  get_filename_component(TESTNAME ${TESTFILE} NAME_WE)
  add_executable(${TESTNAME} ${TESTFILE})
  # Test all targets, not just the best/baseline. This changes the default
  # policy to all-attainable; note that setting -DHWY_COMPILE_* directly can
  # cause compile errors because only one may be set, and other CMakeLists.txt
  # that include us may set them.
  target_compile_options(${TESTNAME} PRIVATE -DHWY_IS_TEST=1)

  target_link_libraries(${TESTNAME} PRIVATE libgemma GTest::Main hwy hwy_contrib hwy_test)

  gtest_discover_tests(${TESTNAME})
endforeach ()

add_executable(gemma_batch_bench evals/gemma_batch_bench.cc)
target_link_libraries(gemma_batch_bench libgemma GTest::Main hwy hwy_contrib nlohmann_json::nlohmann_json)

endif()  # GEMMA_ENABLE_TESTS
```

--------------------------------

### Build Gemma.cpp on Windows using CMake and Visual Studio Build Tools

Source: https://github.com/google/gemma.cpp/blob/main/README.md

These commands configure and build the gemma.cpp project on Windows using CMake with the 'windows' preset, which targets Visual Studio Build Tools. The `-j` flag allows specifying the number of parallel threads for compilation.

```bash
cmake --preset windows
cmake --build --preset windows -j [number of parallel threads to use]
```

--------------------------------

### Conditionally Fetch Gemma.cpp Dependency (Local or Remote)

Source: https://github.com/google/gemma.cpp/blob/main/examples/hello_world/CMakeLists.txt

This CMake logic allows the 'gemma.cpp' dependency to be fetched either from a local relative path or a remote Git repository based on the 'BUILD_MODE' option, providing flexibility for different build environments.

```CMake
option(BUILD_MODE "'local' or 'remote' git fetch for builds")
if (NOT BUILD_MODE)
  set(BUILD_MODE "remote")
endif()
if (BUILD_MODE STREQUAL "local")
  # Relative path to gemma.cpp from examples/hello_world/build/
  FetchContent_Declare(gemma SOURCE_DIR ../../..) 
else()
  FetchContent_Declare(gemma GIT_REPOSITORY https://github.com/google/gemma.cpp.git GIT_TAG a9aa63fd2ea6b786ed0706d619588bfe2d43370e)
endif()
FetchContent_MakeAvailable(gemma)
```

--------------------------------

### Configure Basic CMake Project Settings for Gemma

Source: https://github.com/google/gemma.cpp/blob/main/CMakeLists.txt

This snippet sets the minimum required CMake version, includes the 'FetchContent' module for managing external dependencies, defines the project name as 'gemma', and configures the C++ standard to C++17, ensuring it's required for compilation. It also enables the export of compile commands for IDE integration.

```CMake
cmake_minimum_required(VERSION 3.11)

include(FetchContent)

project(gemma)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
```

--------------------------------

### Migrate Multi-file Weights to Single-file Format

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Command to use the `compression/migrate_weights` tool to convert existing multi-file model weights and tokenizer into a new single-file format, specifying input paths and desired output.

```sh
compression/migrate_weights \
  --tokenizer .../tokenizer.spm --weights .../gemma2-2b-it-sfp.sbs \
  --model gemma2-2b-it --output_weights .../gemma2-2b-it-sfp-single.sbs
```

--------------------------------

### Linking and Including gemma.cpp Library in CMake Project

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Details the necessary CMake commands to link the gemma.cpp, highway, and sentencepiece libraries to an executable and include their respective header directories, completing the library integration process. Users should substitute their executable name.

```CMake
target_link_libraries([Executable Name] libgemma hwy hwy_contrib sentencepiece)
FetchContent_GetProperties(gemma)
FetchContent_GetProperties(sentencepiece)
target_include_directories([Executable Name] PRIVATE ${gemma_SOURCE_DIR})
target_include_directories([Executable Name] PRIVATE ${sentencepiece_SOURCE_DIR})
```

--------------------------------

### Running gemma.cpp in Interactive Terminal Mode

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Explains the default interactive mode of gemma.cpp when invoked without specific arguments, showing the initial output and usage instructions for conversation and quitting. The verbosity is set to 1 by default, enabling this interactive interface.

```console
$ ./gemma [...]
  __ _  ___ _ __ ___  _ __ ___   __ _   ___ _ __  _ __
 / _` |/ _ \ '_ ` _ \| '_ ` _ \ / _` | / __| '_ \| '_ \
| (_| |  __/ | | | | | | | | | | (_| || (__| |_) | |_) |
 \__, |\___|_| |_| |_|_| |_| |_|\__,_(_)___| .__/| .__/
  __/ |                                    | |   | |
 |___/                                     |_|   |_|

tokenizer                     : tokenizer.spm
compressed_weights            : 2b-it-sfp.sbs
model                         : 2b-it
weights                       : [no path specified]
max_generated_tokens          : 2048

*Usage*
  Enter an instruction and press enter (%C reset conversation, %Q quits).

*Examples*
  - Write an email to grandma thanking her for the cookies.
  - What are some historical attractions to visit around Massachusetts?
  - Compute the nth fibonacci number in javascript.
  - Write a standup comedy bit about WebGPU programming.

> What are some outdoorsy places to visit around Boston?

[ Reading prompt ] .....................
```

--------------------------------

### Gemma Class Constructor

Source: https://github.com/google/gemma.cpp/blob/main/DEVELOPERS.md

The `Gemma` struct represents the core inference engine state, encapsulating the tokenizer, weights, and activations. Its constructor is used to create a new Gemma model object, serving as the primary entry point for standard LLM chat applications.

```APIDOC
Gemma(...)
  Description: Constructor for the Gemma model object.
  Purpose: Creates an instance of the Gemma inference engine, holding all necessary state for token generation.
```

--------------------------------

### Loading Gemma.cpp Neural Network Parameters

Source: https://github.com/google/gemma.cpp/blob/main/compression/python/pytree/cpp_load_log.txt

This snippet captures the console output during the initialization phase of the Gemma.cpp model, specifically showing the loading of various neural network parameters. Each line indicates the layer number, the size of the parameter in bytes, and the name of the parameter (e.g., `griffin_conv_w`, `gating_einsum_w`, `pre_attention_norm_scale`). These parameters represent the learned weights, biases, and normalization scales essential for the model's operation across different layers.

```Plain Text
Loading Parameters: (layer=16, size 40960) griffin_conv_w
Loading Parameters: (layer=16, size 10240) griffin_conv_biases
Loading Parameters: (layer=16, size 5242880) griffin_gate_w
Loading Parameters: (layer=16, size 20480) griffin_gate_biases
Loading Parameters: (layer=16, size 10240) griffin_a
Loading Parameters: (layer=16, size 157286400) gating_einsum_w
Loading Parameters: (layer=16, size 78643200) linear_w
Loading Parameters: (layer=16, size 10240) pre_attention_norm_scale
Loading Parameters: (layer=16, size 10240) pre_ffw_norm_scale
Loading Parameters: (layer=16, size 61440) ffw_gating_biases
Loading Parameters: (layer=16, size 10240) ffw_output_biases
Loading Parameters: (layer=17, size 26214400) attn_vec_einsum_w
Loading Parameters: (layer=17, size 78643200) qkv_einsum_w
Loading Parameters: (layer=17, size 157286400) gating_einsum_w
Loading Parameters: (layer=17, size 78643200) linear_w
Loading Parameters: (layer=17, size 10240) pre_attention_norm_scale
Loading Parameters: (layer=17, size 10240) pre_ffw_norm_scale
Loading Parameters: (layer=17, size 61440) ffw_gating_biases
Loading Parameters: (layer=17, size 10240) ffw_output_biases
Loading Parameters: (layer=17, size 10240) attention_output_biases
Loading Parameters: (layer=18, size 26214400) griffin_linear_x_w
Loading Parameters: (layer=18, size 10240) griffin_linear_x_biases
Loading Parameters: (layer=18, size 26214400) griffin_linear_y_w
Loading Parameters: (layer=18, size 10240) griffin_linear_y_biases
Loading Parameters: (layer=18, size 26214400) griffin_linear_out_w
Loading Parameters: (layer=18, size 10240) griffin_linear_out_biases
Loading Parameters: (layer=18, size 40960) griffin_conv_w
Loading Parameters: (layer=18, size 10240) griffin_conv_biases
Loading Parameters: (layer=18, size 5242880) griffin_gate_w
Loading Parameters: (layer=18, size 20480) griffin_gate_biases
Loading Parameters: (layer=18, size 10240) griffin_a
Loading Parameters: (layer=18, size 157286400) gating_einsum_w
Loading Parameters: (layer=18, size 78643200) linear_w
Loading Parameters: (layer=18, size 10240) pre_attention_norm_scale
Loading Parameters: (layer=18, size 10240) pre_ffw_norm_scale
Loading Parameters: (layer=18, size 61440) ffw_gating_biases
Loading Parameters: (layer=18, size 10240) ffw_output_biases
Loading Parameters: (layer=19, size 26214400) griffin_linear_x_w
Loading Parameters: (layer=19, size 10240) griffin_linear_x_biases
Loading Parameters: (layer=19, size 26214400) griffin_linear_y_w
Loading Parameters: (layer=19, size 10240) griffin_linear_y_biases
Loading Parameters: (layer=19, size 26214400) griffin_linear_out_w
Loading Parameters: (layer=19, size 10240) griffin_linear_out_biases
Loading Parameters: (layer=19, size 40960) griffin_conv_w
Loading Parameters: (layer=19, size 10240) griffin_conv_biases
Loading Parameters: (layer=19, size 5242880) griffin_gate_w
Loading Parameters: (layer=19, size 20480) griffin_gate_biases
Loading Parameters: (layer=19, size 10240) griffin_a
Loading Parameters: (layer=19, size 157286400) gating_einsum_w
Loading Parameters: (layer=19, size 78643200) linear_w
Loading Parameters: (layer=19, size 10240) pre_attention_norm_scale
Loading Parameters: (layer=19, size 10240) pre_ffw_norm_scale
Loading Parameters: (layer=19, size 61440) ffw_gating_biases
Loading Parameters: (layer=19, size 10240) ffw_output_biases
Loading Parameters: (layer=20, size 26214400) attn_vec_einsum_w
Loading Parameters: (layer=20, size 78643200) qkv_einsum_w
Loading Parameters: (layer=20, size 157286400) gating_einsum_w
Loading Parameters: (layer=20, size 78643200) linear_w
Loading Parameters: (layer=20, size 10240) pre_attention_norm_scale
Loading Parameters: (layer=20, size 10240) pre_ffw_norm_scale
Loading Parameters: (layer=20, size 61440) ffw_gating_biases
Loading Parameters: (layer=20, size 10240) ffw_output_biases
Loading Parameters: (layer=20, size 10240) attention_output_biases
Loading Parameters: (layer=21, size 26214400) griffin_linear_x_w
Loading Parameters: (layer=21, size 10240) griffin_linear_x_biases
Loading Parameters: (layer=21, size 26214400) griffin_linear_y_w
Loading Parameters: (layer=21, size 10240) griffin_linear_y_biases
Loading Parameters: (layer=21, size 26214400) griffin_linear_out_w
Loading Parameters: (layer=21, size 10240) griffin_linear_out_biases
Loading Parameters: (layer=21, size 40960) griffin_conv_w
Loading Parameters: (layer=21, size 10240) griffin_conv_biases
Loading Parameters: (layer=21, size 5242880) griffin_gate_w
Loading Parameters: (layer=21, size 20480) griffin_gate_biases
Loading Parameters: (layer=21, size 10240) griffin_a
Loading Parameters: (layer=21, size 157286400) gating_einsum_w
Loading Parameters: (layer=21, size 78643200) linear_w
Loading Parameters: (layer=21, size 10240) pre_attention_norm_scale
Loading Parameters: (layer=21, size 10240) pre_ffw_norm_scale
Loading Parameters: (layer=21, size 61440) ffw_gating_biases
Loading Parameters: (layer=21, size 10240) ffw_output_biases
```

--------------------------------

### Gemma CLI Usage Modes and Verbosity Levels

Source: https://github.com/google/gemma.cpp/blob/main/README.md

This section outlines the different interactive usage modes for the `gemma` executable, controlled by the `--verbosity` flag. Each mode offers varying levels of output, from minimal generation output to detailed debug information.

```APIDOC
gemma CLI Usage Modes:
--verbosity 0: Minimal
  Details: Only prints generation output. Suitable as a CLI tool.
--verbosity 1: Default
  Details: Standard user-facing terminal UI.
--verbosity 2: Detailed
  Details: Shows additional developer and debug info.
```

--------------------------------

### Gemma Model Token Generation with Generate()

Source: https://github.com/google/gemma.cpp/blob/main/DEVELOPERS.md

The `model.Generate()` method is the primary entry point for generating tokens from a tokenized prompt. It mutates activation values and invokes a user-defined `StreamFunc` lambda callback for each generated token, allowing applications to process tokens as they arrive. An optional `accept_token` lambda can be provided for constrained decoding scenarios.

```APIDOC
Gemma.Generate(tokenized_prompt: token_id_vector, StreamFunc: lambda, accept_token: lambda = empty_lambda)
  tokenized_prompt: A vector of token IDs representing the input prompt.
  StreamFunc: A callback function (lambda) invoked for each generated token.
  accept_token: An optional callback function (lambda) for constrained decoding, typically a no-op if not used.
  Returns: Mutates internal activation values and streams tokens via StreamFunc.
```

--------------------------------

### Extract Gemma Model and Tokenizer Files from Tar Archive

Source: https://github.com/google/gemma.cpp/blob/main/README.md

This command extracts the contents of the `archive.tar.gz` file, which is typically downloaded from Kaggle. It will produce model weights (e.g., `.sbs` file) and a tokenizer file (`.spm`). This step is skipped if models are downloaded from Hugging Face.

```bash
tar -xf archive.tar.gz
```

--------------------------------

### Convert Image to PPM Format for PaliGemma

Source: https://github.com/google/gemma.cpp/blob/main/README.md

Utility command using `convert` to transform an image (e.g., JPEG) into the binary PPM (P6) format required by PaliGemma, with optional resizing for faster loading.

```sh
convert image.jpeg -resize 224x224^ image.ppm
```

--------------------------------

### Enable ASan/MSan for Debugging with Bazel

Source: https://github.com/google/gemma.cpp/blob/main/DEVELOPERS.md

To enable AddressSanitizer (ASan) or MemorySanitizer (MSan) for detecting memory errors and uninitialized memory, append specific configuration flags to your Bazel build command. These configurations also activate debug-only assertions within Gemma.cpp for enhanced error detection.

```Bazel CLI
bazel build --config=asan
bazel build --config=msan-track-origins
```

--------------------------------

### Define Source Files for the Gemma C++ Project Library

Source: https://github.com/google/gemma.cpp/blob/main/CMakeLists.txt

This section lists all C++ source (.cc) and header (.h, .inl.h) files that constitute the core 'gemma' project library. Files are organized into various subdirectories such as 'compression', 'backprop', 'evals', 'gemma', 'ops', 'paligemma', and 'util', covering different functional modules of the model and its utilities.

```CMake
set(SOURCES
  compression/blob_store.cc
  compression/blob_store.h
  compression/compress.cc
  compression/compress.h
  compression/compress-inl.h
  compression/fields.cc
  compression/fields.h
  compression/io_win.cc
  compression/io.cc
  compression/io.h
  compression/nuq-inl.h
  compression/sfp-inl.h
  compression/shared.h
  compression/test_util-inl.h
  backprop/activations.h
  backprop/backward.cc
  backprop/backward.h
  backprop/backward-inl.h
  backprop/backward_scalar.h
  backprop/common_scalar.h
  backprop/forward.cc
  backprop/forward.h
  backprop/forward-inl.h
  backprop/forward_scalar.h
  backprop/optimizer.cc
  backprop/optimizer.h
  evals/benchmark_helper.cc
  evals/benchmark_helper.h
  evals/cross_entropy.cc
  evals/cross_entropy.h
  gemma/activations.h
  gemma/common.cc
  gemma/common.h
  gemma/configs.cc
  gemma/configs.h
  gemma/gemma-inl.h
  gemma/gemma.cc
  gemma/gemma.h
  gemma/instantiations/bf16.cc
  gemma/instantiations/f32.cc
  gemma/instantiations/nuq.cc
  gemma/instantiations/sfp.cc
  gemma/kv_cache.cc
  gemma/kv_cache.h
  gemma/tensor_index.cc
  gemma/tensor_index.h
  gemma/tokenizer.cc
  gemma/tokenizer.h
  gemma/weights.cc
  gemma/weights.h
  ops/dot-inl.h
  ops/matmul-inl.h
  ops/matmul.cc
  ops/matmul.h
  ops/matvec-inl.h
  ops/ops-inl.h
  ops/ops.h
  ops/sum-inl.h
  paligemma/image.cc
  paligemma/image.h
  util/allocator.cc
  util/allocator.h
  util/app.h
  util/args.h
  util/basics.h
  util/test_util.h
  util/threading.cc
  util/threading.h
  util/topology.cc
  util/topology.h
  )
```

--------------------------------

### Compile gemma.cpp into a Shared Library

Source: https://github.com/google/gemma.cpp/blob/main/README.md

After CMake initialization, navigate to the 'build' directory and run this command to compile gemma.cpp into a shared library. The '-j' flag optimizes compilation by utilizing multiple parallel threads, specifically targeting the 'libgemma' artifact.

```sh
cd build
make -j [number of parallel threads to use] libgemma
```

--------------------------------

### Gemma Transformer Inference Operation

Source: https://github.com/google/gemma.cpp/blob/main/DEVELOPERS.md

The `Transformer()` method performs a single inference operation on a single token, analogous to a `forward()` pass in PyTorch or Jax. While high-level applications typically use `model.Generate()`, `Transformer()` allows for more custom operations by directly mutating `Activations` and `KVCache` through the neural network computation.

```APIDOC
Transformer(token: token_id, Activations: object, KVCache: object)
  token: A single token ID for inference.
  Activations: The activation values of the neural network.
  KVCache: The KV cache state.
  Returns: Mutates Activations and KVCache based on the neural network computation for the given token.
```

=== COMPLETE CONTENT === This response contains all available snippets from this library. No additional content exists. Do not make further requests.