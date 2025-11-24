# Order


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** |  | [readonly] [default to undefined]
**createdAt** | **string** |  | [readonly] [default to undefined]
**updatedAt** | **string** |  | [readonly] [default to undefined]
**currency** | [**CurrencyEnum**](CurrencyEnum.md) |  | [optional] [default to undefined]
**discount** | **number** |  | [optional] [default to undefined]
**tax** | **number** |  | [optional] [default to undefined]
**items** | **Array&lt;number&gt;** |  | [default to undefined]

## Example

```typescript
import { Order } from './api';

const instance: Order = {
    id,
    createdAt,
    updatedAt,
    currency,
    discount,
    tax,
    items,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
