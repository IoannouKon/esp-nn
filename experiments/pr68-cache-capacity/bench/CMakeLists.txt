cmake_minimum_required(VERSION 3.22)
set(EXTRA_COMPONENT_DIRS "${ESP_NN_SOURCE}")
include($ENV{IDF_PATH}/tools/cmake/project.cmake)
project(bench_policy)
