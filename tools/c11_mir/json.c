/* json.c — C11 JSON library entry (thin dispatcher; logic in json_parse.c,
 * json_value.c, json_serialize.c, json_validate.c, sharing the alloc/oom
 * helpers in json_value.c via json_internal.h). This file is a stub so the
 * build can still reference json.o; link the four submodules instead. */
/* All functionality lives in the sibling modules; see those for behavior. */