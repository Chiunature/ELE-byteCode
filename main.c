#include "BaseObj.h"
#include "PikaCompiler.h"
#include "PikaObj.h"
#include "PikaParser.h"
#include "dataStrs.h"
//#include "libpikabinder.h"
#include "pikascript/pikascript-core/dataStrs.h"
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>


int main(int argc, char **argv) {
  char *module_entry = argv[2];
  printf("compiling %s to %s...\r\n", module_entry, argv[4]);
  PIKA_RES res = pikaCompileFileWithOutputName(argv[4], module_entry);
  return res;
}
